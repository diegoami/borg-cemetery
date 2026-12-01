#!/usr/bin/env bash
# two.sh ARM CROWD SEED   (ARM: A shipped, H hopeless-fight prototype)
set -u
S=$SCRATCH
SRC=$S/src; I=$CEMETERY/incidents/2026-12-01-watch-gnome-mage-snaga-2710105
arm=$1; crowd=$2; seed=$3; out=$S/exp/runs2/$arm-$crowd-$seed
case $crowd in
  recorded) spec="snaga:8:6+cave_orc:4:6+orc_tracker:2:7+orc_shaman:2:7";;
  heavy) spec="snaga:14:4+cave_orc:6:5+orc_tracker:2:6+orc_shaman:2:7";;
esac
envs=(SCEN_1677=early SCEN_SPEC=$spec BORG_SCARY_LIST=$I/settings/scary_monsters.txt ANGBAND_BIN=$SRC/build/rust/game/armH)
[ "$arm" = H ] && envs+=(ARM_HOPELESS=1)
mkdir -p "$S/exp/runs2"
[ -e "$out" ] && mv "$out" "$out.old.$$"
env "${envs[@]}" timeout 600 "$SRC/harness/run.sh" "$out" "$seed" 4 1 2709814 exact -- -load $S/runs/in.save >/dev/null 2>&1
python3 - "$out" "$arm" "$crowd" "$seed" <<'P'
import json,sys
out,arm,crowd,seed=sys.argv[1:]
try: d=json.load(open(out+'/summary.json'))
except Exception as e: print(json.dumps({"arm":arm,"crowd":crowd,"seed":int(seed),"error":str(e)})); sys.exit()
msgs=open(out+'/messages.log',errors='replace').read().splitlines()
live=[m for m in msgs if not m.startswith('0 0 ')]
def t(m): return int(m.split()[1])
up=[t(m) for m in live if 'yanked upwards' in m]
lim=up[0] if up else 10**9
rec=[t(m) for m in live if 'The air about you becomes charged' in m]
stairs=[t(m) for m in live if 'You enter a maze of' in m]
print(json.dumps({"arm":arm,"crowd":crowd,"seed":int(seed),"dead":bool(d['dead']),"cause":d.get('death_cause',''),
 "end_depth":d['depth'],"end_turn":d['game_turns'],"recall_read":rec[0] if rec else None,"recalled":up[0] if up else None,
 "left_by_stairs":stairs[0] if stairs else None,
 "phases":sum(1 for m in live if '# Reading Scroll' in m and 'Phase Door' in m and t(m)<lim),
 "cures":sum(1 for m in live if '# Quaffing' in m and 'Cure' in m and t(m)<lim),
 "hopeless":sum(1 for m in live if 'Hopeless fight (' in m)}))
P
