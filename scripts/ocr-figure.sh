#!/bin/sh
# Prints the skeleton of figures/figure-NN.json for figure N: the original image's URL, hash and size, and every
# line of Chinese text macOS Vision finds in it, with its box in pixels. Fill in each "text" (English), then run
# scripts/translate-figure.sh NN.   Usage: scripts/ocr-figure.sh N > figures/figure-NN.json
# macOS only (Vision framework). The first run compiles scripts/ocr-figure.swift into ~/.cache/orca-handbook.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
n=$1
n=$(expr "$n" + 0 || true)  # expr exits 1 when the result is 0 (figure 0), which set -e would treat as failure
nn=$(printf '%02d' "$n")
cache=${ORCA_FIGURE_CACHE:-$HOME/.cache/orca-handbook}
mkdir -p "$cache/originals"
url=$(grep -h -o "^!\[图 $n\]([^)]*)" "$root"/source/zh/*.md | sed 's/^[^(]*(//; s/)$//' | head -n 1)
[ -n "$url" ] || { echo "ocr-figure: no figure $n in source/zh" >&2; exit 1; }
orig=$cache/originals/figure-$nn.jpg
[ -f "$orig" ] || { curl -fsSL "$url" -o "$orig.$$" && mv "$orig.$$" "$orig"; }
bin=$cache/ocr-figure
if [ ! -x "$bin" ]; then
  swiftc -O "$root/scripts/ocr-figure.swift" -o "$bin.$$" >/dev/null 2>&1 || {
    # An SDK newer than the compiler fails to build; try each installed one.
    for sdk in /Library/Developer/CommandLineTools/SDKs/MacOSX*.sdk; do
      swiftc -O -sdk "$sdk" "$root/scripts/ocr-figure.swift" -o "$bin.$$" >/dev/null 2>&1 && break
    done
  }
  [ -x "$bin.$$" ] || { echo "ocr-figure: could not build scripts/ocr-figure.swift (needs swiftc and a matching SDK)" >&2; exit 1; }
  mv "$bin.$$" "$bin"
fi
sha=$(shasum -a 256 "$orig" | cut -d' ' -f1)
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
"$bin" "$orig" > "$tmp"
python3 - "$url" "$sha" "$tmp" <<'PY'
import json
import sys

url, sha, path = sys.argv[1:4]
d = json.load(open(path))
print("{")
print('"source": %s,' % json.dumps(url))
print('"sha256": "%s",' % sha)
print('"width": %d, "height": %d,' % (d["width"], d["height"]))
print('"lines": [')
rows = [json.dumps({"zh": l["text"], "box": [l["x"], l["y"], l["w"], l["h"]], "text": ""}, ensure_ascii=False) for l in d["lines"]]
print(",\n".join(rows))
print("]}")
PY
