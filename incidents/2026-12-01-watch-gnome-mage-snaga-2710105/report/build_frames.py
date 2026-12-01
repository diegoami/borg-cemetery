#!/usr/bin/env python3
"""Frames for the #1677 report, in the zoo death-report format (record.py's frames.json).

    build_frames.py CASE_DIR REC_DIR OUT.json

CASE_DIR: the Cemetery case (death map, message excerpts, final frames).
REC_DIR: A, B, C run dirs (keys.log, summary.json) and A-record, B-record, C-record
recorder dirs from the counterfactual scenario (seed 1, recorded crowd).
"""
import gzip, json, re, sys
from pathlib import Path
sys.path.insert(0, '/home/user/borg-zoo/.claude/skills/death-report/scripts')
from record import counts, gear, A  # noqa: E402

case, rec, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
NOISE = ('# Tracking', '# There was', '# Forgetting', '# QUAKE', '# Creating', '# Removing', '# PAIN', '# HIT_BY',
         '# MISS_BY', '# SPELL_', '# DIED')

# --- the original death: the dump's level map around the @ (the watch kept no full screens) ---
lines = (case / 'Borg261201093957-death.map').read_text().splitlines()
grid = lines[6:]                      # line 6 of the dump is map row y = 0
py = next(y for y, r in enumerate(grid) if '@' in r); px = grid[py].index('@')
x0, y0 = max(0, px - 40), max(0, py - 12)
rows = [(grid[y][x0:x0 + 80] if y < len(grid) else '').ljust(80) for y in range(y0, y0 + 24)]
attr = ''.join('b' if ch == '@' else ('3' if ch == 'o' else '1') for r in rows for ch in r)  # @ yellow, o orange
msgs = [json.loads(l) for l in gzip.open(case / 'messages-excerpts.jsonl.gz', 'rt')]
fight = [m for m in msgs if m['turn'] >= 2709229]
fight_text = '\n'.join(m['text'] for m in fight)
def window(lo, hi):
    return [m['text'] for m in fight if lo <= m['turn'] < hi and not m['text'].startswith(NOISE)]
finals = [json.loads(l) for l in gzip.open(case / 'final-frames.jsonl.gz', 'rt')]
base = dict(rows=rows, attr=attr, dl=12, cl=18, msp=33, mhp=71, sp=0)
thinks = [(2710045, 47), (2710057, 48), (2710070, 40), (2710082, 21), (2710095, 8), (2710105, -6)]
frames = [base | dict(i=k, turn=t, hp=hp, msgs=window(t, thinks[k + 1][0] if k + 1 < len(thinks) else 2710200))
          for k, (t, hp) in enumerate(thinks)]
original = dict(dir='original', cls='Mage', race='Gnome', seed=495748224, cause='a snaga', cl=18, dl=12, turn=2710105,
                keys=0, frames=frames, after=window(2710105, 2710200), equip=[], quiver=[], inv=gear(finals[-1]),
                total_frames=len(finals), evidence='recorded', note='the recorded death (watched PBorg game)',
                sub='Recorded watch, Track P e1ce7490. The watch kept no full screens: the screen is the death dump’s level map around the @ at turn 2,710,105, the same on every step; the messages are the recorded ones of each Borg decision after the Recall read.',
                **counts(fight_text))

def scenario(arm, label, cause_alive):
    r = rec / f'{arm}-record'
    fr = [json.loads(l) for l in open(r / 'frames.jsonl')]
    mm = {}
    for l in open(r / 'messages.jsonl'):
        m = json.loads(l); mm.setdefault(m['frame'], []).append(m['text'])
    g, at, scr = [' '] * 1920, ['1'] * 1920, []
    for f in fr:
        for i, ch, a in f['cells']:
            if 0 <= i < 1920:
                g[i] = chr(ch) if ch >= 32 else ' '; at[i] = A[a] if 0 <= a < len(A) else '1'
        if f['cells'] and f['turn'] >= 2706814:
            scr.append(dict(i=f['index'], turn=f['turn'], hp=f['hp'], mhp=f['max_hp'], sp=f['sp'], msp=f['max_sp'], dl=f['depth'],
                            cl=f['level'], rows=[''.join(g[k * 80:(k + 1) * 80]) for k in range(24)], attr=''.join(at)))
    while scr and scr[0]['turn'] == 2706814 and scr[0]['hp'] == scr[0]['mhp']:
        scr.pop(0)   # the load screen, drawn before the scenario set HP 47
    idx = [x['i'] for x in scr]
    first = idx[0]
    outf = [x | {'msgs': [t for q in range(idx[k - 1] + 1 if k else 0, x['i'] + 1) for t in mm.get(q, [])
                          if not (k == 0 and q < first and not t.startswith('#'))][-60:]} for k, x in enumerate(scr)]
    s = json.loads((rec / arm / 'summary.json').read_text())
    text = (rec / arm / 'messages.log').read_text(errors='replace')
    alive = not s['dead']
    return dict(dir=f'scenario-{arm}', cls='Mage', race='Gnome', seed=1, cause=s['death_cause'] or cause_alive, cl=s['clevel'],
                dl=s['depth'], turn=s['game_turns'], keys=sum(1 for _ in open(rec / arm / 'keys.log')), frames=outf,
                after=[t for q in sorted(mm) if q > idx[-1] for t in mm[q]], equip=[], quiver=[], inv=gear(fr[-1]),
                total_frames=len(fr), evidence='scenario', note=label,
                sub=f'Constructed scenario (not this life): living save 2,706,814 put in the death situation, fresh Borg, seed 1, recorded crowd. {label}. Every screen recorded; the keys equal the batch run’s.',
                **counts(text))

LAST = {'1': 'melee', '2': 'throw', '3': 'sling', '4': 'Magic Missile spell', '73': 'Magic Missile wand'}
def fix(d):
    left = 0
    for g in d['inv']:
        m = re.match(r'Cure (?:Light|Serious|Critical) Wounds(?: ×(\d+))?$', g)
        if m: left += int(m.group(1) or 1)
    d['cure_left'] = left
    t = d['last'].replace('type ', '')
    d['last'] = LAST.get(t, d['last'])
    return d

data = [original,
        scenario('A', 'arm A: shipped Borg', ''),
        scenario('B', 'arm B: drinks when no cure covers', 'nothing: recalled to town alive'),
        scenario('C', 'arm C: recall-wait cure on', 'nothing: recalled to town alive')]
data = [fix(d) for d in data]
out.write_text(json.dumps(data))
for d in data:
    print(d['dir'], len(d['frames']), 'screens', d['cause'], 'cures', d['cures'], 'left', d['cure_left'], 'last', d['last'])
