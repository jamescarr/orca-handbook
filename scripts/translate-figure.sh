#!/bin/sh
# Writes docs/img/figure-NN.jpg: the original figure with its Chinese text replaced, in place, by the English in
# figures/figure-NN.json. The artwork is untouched. Prints one line per text line (OVERFLOW marks text that did not
# fit its box) and exits 2 if any line is OVERFLOW, UNTRANSLATED or an ERROR; the image is still written so you can look.
# Usage: scripts/translate-figure.sh NN      (NN = the figure number, two digits)
# Needs headless Chrome (or Brave, Chromium), curl, python3 and, for the JPEG, macOS sips.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
nn=$(printf '%02d' "$(expr "$1" + 0)")
spec=$root/figures/figure-$nn.json
[ -f "$spec" ] || { echo "translate-figure: no $spec" >&2; exit 1; }
field() { python3 -c 'import json, sys; print(json.load(open(sys.argv[1]))[sys.argv[2]])' "$spec" "$1"; }
url=$(field source); sha=$(field sha256); w=$(field width); h=$(field height)
cache=${ORCA_FIGURE_CACHE:-$HOME/.cache/orca-handbook}/originals
mkdir -p "$cache"
orig=$cache/figure-$nn.jpg
[ -f "$orig" ] || { curl -fsSL "$url" -o "$orig.$$" && mv "$orig.$$" "$orig"; }
got=$(shasum -a 256 "$orig" | cut -d' ' -f1)
[ "$got" = "$sha" ] || { echo "translate-figure: the original at $url differs from the sha256 in the spec ($got)" >&2; exit 1; }
for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
         "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" \
         "$(command -v google-chrome 2>/dev/null || true)" "$(command -v chromium 2>/dev/null || true)"; do
  [ -n "$c" ] && [ -x "$c" ] && chrome=$c && break
done
[ -n "${chrome:-}" ] || { echo "translate-figure: no Chrome, Brave or Chromium found" >&2; exit 1; }
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
page="file://$root/scripts/translate-figure.html?spec=file://$spec&image=file://$orig"
flags="--headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --allow-file-access-from-files --virtual-time-budget=5000 --window-size=$w,$h"
# The page reports one console line per text line, then END; the screenshot is taken after it has finished drawing.
"$chrome" $flags --enable-logging=stderr --v=0 --screenshot="$tmp/out.png" "$page" 2> "$tmp/log" >/dev/null || true
sed -n 's/.*"FIGURE-REPORT \(.*\)", source: file.*/\1/p' "$tmp/log" > "$tmp/report"
[ -s "$tmp/out.png" ] || { echo "translate-figure: Chrome produced no image" >&2; exit 1; }
grep -q '^END$' "$tmp/report" || { echo "translate-figure: the page did not finish (is the spec valid JSON?)" >&2; exit 1; }
sips -s format jpeg -s formatOptions 90 "$tmp/out.png" --out "$root/docs/img/figure-$nn.jpg" >/dev/null
grep -v '^END$' "$tmp/report" || true
echo "$root/docs/img/figure-$nn.jpg"
if grep -q -E '^(OVERFLOW|UNTRANSLATED|ERROR)' "$tmp/report"; then exit 2; fi
