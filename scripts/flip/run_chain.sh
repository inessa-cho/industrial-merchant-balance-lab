#!/usr/bin/env bash
# Run one experiment spec on Flip-2 as a chain of bounded, sequential Flip Farm jobs (Mac side).
#
#   scripts/flip/run_chain.sh SPEC TAG MAX_JOBS LOGDIR
#
# Job names are ${JOB_PREFIX:-r001}-TAG-N (set JOB_PREFIX=r002 for round-002).
# Each job: submit.sh --workers 2 --max-seconds 3300 (the approved configuration), start the read-only device
# sampler, wait for the farm job to reach a terminal state, stop the sampler, `farm queue collect` (sha256
# verified), merge_collected.py into runs/<experiment_id>-flip2 (duplicate-safe). The next job resumes the
# same device store. Stops when the plan is complete, after MAX_JOBS jobs, or at the first job that is not
# rc=0 / merge that is not clean. It never deletes anything and never changes farm configuration.
set -euo pipefail
SPEC=$1; TAG=$2; MAXJOBS=$3; LOGDIR=$4
ROOT=$(cd "$(dirname "$0")/../.." && pwd); cd "$ROOT"
FARM=${FARM:-$HOME/Development/hugging-face-farm/scripts/farm}
RESULTS=${FARM_RESULTS:-$HOME/HuggingFaceFarm/results}
EXP=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['experiment_id'])" "$SPEC")
STATE=runs/$EXP-flip2
mkdir -p "$LOGDIR"
log() { echo "[$(date '+%F %T')] $*" | tee -a "$LOGDIR/chain.log"; }

for n in $(seq 1 "$MAXJOBS"); do
  JOB=${JOB_PREFIX:-r001}-$TAG-$n
  log "$JOB: submit $SPEC"
  ssh -n -o BatchMode=yes flip2 "rm -f ~/im/logs/STOP-$JOB ~/im/logs/samples-$JOB.jsonl; cd ~/im/current && setsid -f ~/farm/venvs/base/bin/python scripts/flip/sample_device.py --out ~/im/logs/samples-$JOB.jsonl --interval 15 --state \$HOME/im/state/$EXP --until-file ~/im/logs/STOP-$JOB --max-seconds 4500 </dev/null >/dev/null 2>&1"
  scripts/flip/submit.sh "$SPEC" "$JOB" --workers 2 --max-seconds 3300 --timeout 4200 >>"$LOGDIR/chain.log" 2>&1
  while :; do
    st=$("$FARM" queue show "$JOB" 2>/dev/null | head -1 | sed -nE 's/.* on flip2: ([a-z]+).*/\1/p')
    case "$st" in completed|failed|cancelled) break;; esac
    sleep 60
  done
  ssh -o BatchMode=yes flip2 "touch ~/im/logs/STOP-$JOB"
  "$FARM" queue show "$JOB" >"$LOGDIR/$JOB.show.txt" 2>&1 || true
  log "$JOB: $st"
  [ "$st" = completed ] || { log "STOP: $JOB ended $st"; exit 1; }
  "$FARM" queue collect "$JOB" >>"$LOGDIR/chain.log" 2>&1
  scp -q "flip2:im/logs/samples-$JOB.jsonl" "$LOGDIR/" || log "warn: sampler file missing for $JOB"
  python3 scripts/flip/merge_collected.py "$SPEC" "$RESULTS/$JOB" --state "$STATE" >"$LOGDIR/$JOB.merge.json" \
    || { log "STOP: merge failed for $JOB"; exit 1; }
  read -r integ safe added planned < <(python3 -c "import json,sys;d=json.load(open(sys.argv[1]));print(d['integrity'],d['device_cleanup_safe'],d['results'][0]['added'],d['mac_counts']['planned'])" "$LOGDIR/$JOB.merge.json")
  log "$JOB: merged +$added, mac planned=$planned, integrity=$integ, complete=$safe"
  [ "$integ" = ok ] || { log "STOP: integrity $integ"; exit 1; }
  [ "$safe" = True ] && { log "$EXP complete"; exit 0; }
done
log "STOP: $EXP not complete after $MAXJOBS jobs"; exit 2
