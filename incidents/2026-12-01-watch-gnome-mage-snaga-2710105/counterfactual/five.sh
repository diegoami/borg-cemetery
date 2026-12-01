#!/usr/bin/env bash
# one.sh ARM CROWD SEED
set -u
S=$SCRATCH
SRC=$S/src2; I=$CEMETERY/incidents/2026-12-01-watch-gnome-mage-snaga-2710105
arm=$1; crowd=$2; seed=$3; out=$S/exp5/runs/$arm-$crowd-$seed
case $crowd in
  recorded) spec="snaga:4:1+snaga:4:3+cave_orc:2:3+orc_tracker:1:4";;
  heavy) spec="snaga:8:1+snaga:2:3+cave_orc:3:2+orc_tracker:1:3";;
esac
envs=(SCEN_1677=1 SCEN_SPEC=$spec BORG_SCARY_LIST=$I/settings/scary_monsters.txt ANGBAND_BIN=$SRC/build/rust/game/angband)
[ "$arm" = H ] && envs+=(PBORG_SET=borg_param_caution_recall_horde_wait=1)
[ "$arm" = C ] && envs+=(PBORG_SET=borg_param_caution_recall_wait_as_usual=0)
rm -rf "$out"
env "${envs[@]}" timeout 300 "$SRC/harness/run.sh" "$out" "$seed" 4 1 2707300 exact -- -load $S/runs/in.save >/dev/null 2>&1
python3 - "$out" "$arm" "$crowd" "$seed" <<'P'
import json,sys,re
out,arm,crowd,seed=sys.argv[1:]
try: d=json.load(open(out+'/summary.json'))
except Exception as e: print(json.dumps({"arm":arm,"crowd":crowd,"seed":int(seed),"error":str(e)})); sys.exit()
msgs=open(out+'/messages.log',errors='replace').read().splitlines()
q=sum(1 for m in msgs if '# Quaffing' in m and ' 0 0 0 ' not in m[:8])
first=[int(m.split()[1]) for m in msgs if 'You feel yourself yanked upwards' in m]
lim=first[0] if first else 10**9
drinks=[m for m in msgs if '# Quaffing' in m and not m.startswith('0 0 ') and int(m.split()[1])<lim]
recalled=d['depth']==0
print(json.dumps({"arm":arm,"crowd":crowd,"seed":int(seed),"dead":bool(d['dead']),"recalled":recalled,
 "end_turn":d['game_turns'],"cause":d.get('death_cause',''),"quaffs":len(drinks),"stop":d['stop_reason'],
 "recall_turn":first[0] if first else None}))
P
