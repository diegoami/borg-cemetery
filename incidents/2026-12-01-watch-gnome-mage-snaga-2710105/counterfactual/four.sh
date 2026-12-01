#!/usr/bin/env bash
# four.sh ARM SCEN SEED   ARM: A shipped | V3 horde verdict (+ mana reserve)
#   SCEN: arrival | corridor | small | stairs
set -u
S=$SCRATCH
SRC=$S/src; I=$CEMETERY/incidents/2026-12-01-watch-gnome-mage-snaga-2710105
arm=$1; scen=$2; seed=$3; out=$S/exp/runs4/$arm-$scen-$seed
crowd="snaga:8:7+cave_orc:4:7+orc_tracker:2:7+orc_shaman:2:7"
envs=(SCEN_1677=early BORG_SCARY_LIST=$I/settings/scary_monsters.txt ANGBAND_BIN=$SRC/build/rust/game/armV3)
case $scen in
  arrival) envs+=(SCEN_STAFF=5 SCEN_SPEC=$crowd);;
  corridor) envs+=(SCEN_POS=144,22 SCEN_MAP=12 SCEN_SPEC=$crowd);;
  small) envs+=(SCEN_SPEC=snaga:3:4 SCEN_WAKE=6);;
  stairs) envs+=(SCEN_STAIR=142,21 SCEN_SPEC=$crowd);;
  early) envs+=(SCEN_SPEC=$crowd);;
esac
[ "$arm" = V3 ] && envs+=(ARM_HOPELESS=1 ARM_MANA=1)
[ "$arm" = V3b ] && envs+=(ARM_HOPELESS=1 ARM_MANA=1 HOPELESS_RECALL_FIRST=1)
[ "$arm" = P ] && envs+=(PHASE_SURROUNDED=1)
[ "$arm" = Lit ] && envs+=(ARM_HOPELESS=1 ARM_MANA=1 HOPELESS_RECALL_FIRST=1 PHASE_SURROUNDED=1 HORDE_RULE=literal)
[ "$arm" = H ] && envs+=(PBORG_SET=borg_param_hopeless_fight=1)
[ "$arm" = AL ] && envs+=(SCEN_LIGHTEN=1)
[ "$arm" = NetL ] && envs+=(SCEN_LIGHTEN=1 ARM_HOPELESS=1 ARM_MANA=1 HOPELESS_RECALL_FIRST=1 PHASE_SURROUNDED=1 HORDE_POOL=1)
[ "$arm" = Net ] && envs+=(ARM_HOPELESS=1 ARM_MANA=1 HOPELESS_RECALL_FIRST=1 PHASE_SURROUNDED=1 HORDE_POOL=1)
[ "$arm" = Sup ] && envs+=(ARM_HOPELESS=1 ARM_MANA=1 HOPELESS_RECALL_FIRST=1 PHASE_SURROUNDED=1 HORDE_RULE=supply HORDE_POOL=1)
[ "$arm" = P0 ] && envs+=(PHASE_SURROUNDED=1 PHASE_ALWAYS=1)
[ "$arm" = V3bP ] && envs+=(ARM_HOPELESS=1 ARM_MANA=1 HOPELESS_RECALL_FIRST=1 PHASE_SURROUNDED=1)
mkdir -p "$S/exp/runs4"
[ -e "$out" ] && mv "$out" "$out.old.$$"
env "${envs[@]}" timeout 900 "$SRC/harness/run.sh" "$out" "$seed" 4 1 2709814 exact -- -load $S/runs/in.save >/dev/null 2>&1
python3 - "$out" "$arm" "$scen" "$seed" <<'P'
import json,sys,re
out,arm,scen,seed=sys.argv[1:]
try: d=json.load(open(out+'/summary.json'))
except Exception as e: print(json.dumps({"arm":arm,"scen":scen,"seed":int(seed),"error":str(e)})); sys.exit()
live=[m for m in open(out+'/messages.log',errors='replace').read().splitlines() if not m.startswith('0 0 ')]
t=lambda m:int(m.split()[1])
up=[t(m) for m in live if 'yanked upwards' in m]; lim=up[0] if up else 10**9
rec=[t(m) for m in live if 'The air about you becomes charged' in m]
lvl=[t(m) for m in live if 'You enter a maze of' in m]
v=[m for m in live if '# Horde verdict' in m]
print(json.dumps({"arm":arm,"scen":scen,"seed":int(seed),"dead":bool(d['dead']),"cause":d.get('death_cause',''),"end_depth":d['depth'],
 "recall_read":rec[0] if rec else None,"recalled":up[0] if up else None,
 "left_by_stairs":(lvl[0] if lvl and (not up or lvl[0]<up[0]) else None),
 "first_verdict":(('LOST' if ('LOST' in v[0] or ': lost' in v[0]) else 'won') if v else None),"verdicts_lost":sum(('LOST' in m or ': lost' in m) for m in v),"verdicts_won":sum(': won' in m for m in v),
 "verdict_text":(v[0].split('# ',1)[1] if v else None),
 "channel_moves":sum('channel at' in m for m in live),"hopeless":sum('# Hopeless fight (' in m for m in live),
 "teleports":sum(('# Using Staff of Teleportation' in m or '# Casting Teleport Self' in m) and t(m)<lim for m in live),
 "forecast_overridden":sum('refuses: overridden' in m for m in live),"stairs_note":sum('leaving by a reachable staircase' in m for m in live),
 "kills":sum(1 for m in live if t(m)<lim and re.search(r' (dies|is destroyed)\.$',m)),
 "phases":sum('# Reading Scroll' in m and 'Phase Door' in m and t(m)<lim for m in live),
 "phase_skipped_winnable":sum('judged winnable' in m for m in live),
 "surround_phases":sum('# Surrounded phase' in m and t(m)<lim for m in live),
 "cures":sum('# Quaffing' in m and 'Cure' in m and t(m)<lim for m in live)}))
P
