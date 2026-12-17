#!/bin/sh
# Renders an SVG figure to a PNG with headless Chrome so you can look at it before committing.
# Usage: scripts/render-figure.sh docs/img/figure-01.svg [out.png]   (default out: /tmp/<name>.png)
set -eu
svg=$1
out=${2:-/tmp/$(basename "$svg" .svg).png}
for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
         "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" \
         "$(command -v google-chrome 2>/dev/null || true)" "$(command -v chromium 2>/dev/null || true)"; do
  [ -n "$c" ] && [ -x "$c" ] && chrome=$c && break
done
[ -n "${chrome:-}" ] || { echo "render-figure: no Chrome, Brave or Chromium found" >&2; exit 1; }
size=$(sed -n 's/.*viewBox="0 0 \([0-9]*\) \([0-9]*\)".*/\1,\2/p' "$svg" | head -n 1)
[ -n "$size" ] || { echo "render-figure: $svg has no viewBox=\"0 0 W H\"" >&2; exit 1; }
rm -f "$out"
"$chrome" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
  --window-size="$size" --screenshot="$out" "file://$(cd "$(dirname "$svg")" && pwd)/$(basename "$svg")" >/dev/null 2>&1 || true
[ -s "$out" ] || { echo "render-figure: Chrome produced no image for $svg" >&2; exit 1; }
echo "$out"
