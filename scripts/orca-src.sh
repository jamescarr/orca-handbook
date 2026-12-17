#!/bin/sh
# Prints the path of a read-only checkout of stablyai/orca at the tag in ORCA_VERSION.
# First use clones it: one commit, no history, only src/, docs/site/content/ and skills/.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
tag=$(tr -d '[:space:]' < "$root/ORCA_VERSION")
cache=${ORCA_SRC_CACHE:-$HOME/.cache/orca-handbook}
dir=$cache/orca-$tag
if [ ! -f "$dir/.ready" ]; then
  mkdir -p "$cache"
  # mkdir is atomic: one process clones, the others wait for .ready.
  if mkdir "$dir.lock" 2>/dev/null; then
    trap 'rmdir "$dir.lock" 2>/dev/null || true' EXIT
    if [ ! -f "$dir/.ready" ]; then
      rm -rf "$dir"
      git clone --quiet --depth 1 --filter=blob:none --sparse --branch "$tag" \
        https://github.com/stablyai/orca.git "$dir" >&2
      git -C "$dir" sparse-checkout set src docs/site/content skills >&2
      touch "$dir/.ready"
    fi
  else
    i=0
    while [ ! -f "$dir/.ready" ]; do
      i=$((i + 1))
      if [ "$i" -gt 900 ]; then
        echo "orca-src: no checkout after 15 minutes; if no clone is running, rmdir $dir.lock" >&2
        exit 1
      fi
      sleep 1
    done
  fi
fi
printf '%s\n' "$dir"
