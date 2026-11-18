#!/bin/sh
# Check out the pinned engine and Agent Lab commits into vendor/ (git-ignored).
#   scripts/fetch_deps.sh                                   # from the repository URLs in deps.lock.json
#   scripts/fetch_deps.sh ENGINE_SRC AGENT_LAB_SRC          # from local clones or bundles (offline, e.g. on Flip-2)
set -e
cd "$(dirname "$0")/.."
get() { python3 -c "import json;print(json.load(open('deps.lock.json'))['$1']['$2'])"; }
fetch() {  # name src
  COMMIT=$(get "$1" commit); DEST=$(get "$1" checkout); SRC=${2:-$(get "$1" repository)}
  if [ ! -d "$DEST/.git" ]; then mkdir -p vendor; git clone --quiet --no-checkout "$SRC" "$DEST"; fi
  git -C "$DEST" cat-file -e "$COMMIT^{commit}" 2>/dev/null || git -C "$DEST" fetch --quiet "$SRC"
  git -C "$DEST" -c advice.detachedHead=false checkout --quiet "$COMMIT"
  echo "$1 pinned at $(git -C "$DEST" rev-parse HEAD) in $DEST"
}
fetch engine "$1"
fetch agent_lab "$2"
