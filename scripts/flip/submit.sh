#!/bin/sh
# Submit one bounded Industrial Merchant job to Flip-2 through the existing Flip Farm queue (Mac side).
#
#   scripts/flip/submit.sh SPEC NAME [--workers W] [--max-runs N] [--max-seconds S] [--partition K/N] [--timeout SEC]
#
# SPEC is relative to the deployed Balance Lab checkout (~/im/current on Flip-2), e.g. specs/ops-smoke-flip2.json.
# Jobs are class "secondary" (interruptible: drain-aware, resumable), project "industrial-merchant", node flip2.
# The device-side store is ~/im/state/<experiment_id>/v<version>/ and persists across jobs of the same spec.
# Nothing here bypasses the farm: farm-agent applies the mode, worker lock, thermal and battery policies.
set -e
[ $# -ge 2 ] || { sed -n '2,9p' "$0"; exit 2; }
SPEC=$1; NAME=$2; shift 2
WORKERS=1; MAXRUNS=""; MAXSEC=""; PART=""; TIMEOUT=0
while [ $# -gt 0 ]; do
  case $1 in
    --workers) WORKERS=$2; shift 2 ;;
    --max-runs) MAXRUNS="--max-runs $2"; shift 2 ;;
    --max-seconds) MAXSEC="--max-seconds $2"; shift 2 ;;
    --partition) PART="--partition $2"; shift 2 ;;
    --timeout) TIMEOUT=$2; shift 2 ;;
    *) echo "unknown option $1" >&2; exit 2 ;;
  esac
done
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
EXP=$(python3 -c "import json,sys;s=json.load(open(sys.argv[1]));print(s['experiment_id'] + '/v' + str(s['version']))" "$ROOT/$SPEC")
FARM=${FARM_CLI:-$HOME/Development/hugging-face-farm/scripts/farm}
DEVHOME=${IM_DEVICE_HOME:-/data/data/com.termux/files/home}   # farm-agent runs commands without a shell: no ~ expansion
exec "$FARM" queue submit --id "$NAME" --name "$NAME" --class secondary --project industrial-merchant --node flip2 \
  --cpu-workers "$WORKERS" --retries 1 --backoff 60 --timeout "$TIMEOUT" --min-mem-mb 600 -- \
  python "$DEVHOME/im/current/scripts/flip/im_farm_job.py" --spec "$SPEC" --state "$DEVHOME/im/state/$EXP" --workers "$WORKERS" $MAXRUNS $MAXSEC $PART
