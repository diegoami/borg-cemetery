#!/usr/bin/env bash
# three.sh ARM CROWD STAIRS SEED
#   ARM: A shipped | R early Recall | S pending-Recall survival | M mana reserve (R, S, M: both triggers)
#        F1 R+S+M, optimistic-race trigger | F2 F1 plus the horde trigger
#   CROWD: recorded | heavy     STAIRS: removed | keep
set -u
S=$SCRATCH
SRC=$S/src; I=$CEMETERY/incidents/2026-12-01-watch-gnome-mage-snaga-2710105
arm=$1; crowd=$2; stairs=$3; seed=$4; out=$S/exp/runs3/$arm-$crowd-$stairs-$seed
case $crowd in
  recorded) spec="snaga:8:6+cave_orc:4:6+orc_tracker:2:7+orc_shaman:2:7";;
  heavy) spec="snaga:14:4+cave_orc:6:5+orc_tracker:2:6+orc_shaman:2:7";;
esac
envs=(SCEN_1677=early SCEN_SPEC=$spec SCEN_STAIRS=$stairs BORG_SCARY_LIST=$I/settings/scary_monsters.txt ANGBAND_BIN=$SRC/build/rust/game/armV2)
case $arm in
  R) envs+=(ARM_HOPELESS=1 HOPELESS_HORDE=1 ARM_R=1);;
  S) envs+=(ARM_HOPELESS=1 HOPELESS_HORDE=1 ARM_S=1);;
  M) envs+=(ARM_HOPELESS=1 HOPELESS_HORDE=1 ARM_MANA=1);;
  F1) envs+=(ARM_HOPELESS=1 ARM_R=1 ARM_S=1 ARM_MANA=1);;
  F2) envs+=(ARM_HOPELESS=1 ARM_R=1 ARM_S=1 ARM_MANA=1 HOPELESS_HORDE=1);;
esac
mkdir -p "$S/exp/runs3"
[ -e "$out" ] && mv "$out" "$out.old.$$"
env "${envs[@]}" timeout 900 "$SRC/harness/run.sh" "$out" "$seed" 4 1 2709814 exact -- -load $S/runs/in.save >/dev/null 2>&1
python3 - "$out" "$arm" "$crowd" "$stairs" "$seed" <<'P'
import json,sys
out,arm,crowd,stairs,seed=sys.argv[1:]
try: d=json.load(open(out+'/summary.json'))
except Exception as e: print(json.dumps({"arm":arm,"crowd":crowd,"stairs":stairs,"seed":int(seed),"error":str(e)})); sys.exit()
live=[m for m in open(out+'/messages.log',errors='replace').read().splitlines() if not m.startswith('0 0 ')]
t=lambda m:int(m.split()[1])
up=[t(m) for m in live if 'yanked upwards' in m]; lim=up[0] if up else 10**9
rec=[t(m) for m in live if 'The air about you becomes charged' in m]
lvl=[t(m) for m in live if 'You enter a maze of' in m]
print(json.dumps({"arm":arm,"crowd":crowd,"stairs":stairs,"seed":int(seed),"dead":bool(d['dead']),"cause":d.get('death_cause',''),
 "end_depth":d['depth'],"recall_read":rec[0] if rec else None,"recalled":up[0] if up else None,
 "left_by_stairs":(lvl[0] if lvl and (not up or lvl[0]<up[0]) else None),
 "trigger_race":sum('optimistic race lost' in m for m in live),"trigger_horde":sum('horde: race uncertified' in m for m in live),
 "stairs_first":sum('staircase is reachable, taking it' in m for m in live),
 "forecast_overridden":sum('refuses: overridden' in m for m in live),
 "teleport_self":sum('# Casting Teleport Self' in m and t(m)<lim for m in live),
 "pending_escapes":sum('Recall pending: threatened, escaping' in m for m in live),
 "phases":sum('# Reading Scroll' in m and 'Phase Door' in m and t(m)<lim for m in live),
 "cures":sum('# Quaffing' in m and 'Cure' in m and t(m)<lim for m in live)}))
P
