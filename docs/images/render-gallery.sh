#!/usr/bin/env bash
set -euo pipefail
# Recompose the published, fictional illustrations without redrawing the app UI.
desktop="$1"
mobile="$2"
icon="$3"
out="$4"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
magick "$desktop" -resize 1100x690 "$tmp/desktop.png"
magick "$mobile" -resize 319x690 "$tmp/mobile.png"
inkscape "$icon" --export-type=png --export-width=48 --export-height=48 --export-filename="$tmp/icon.png" >/dev/null 2>&1
magick -size 1600x900 xc:'#173654' \
    -fill '#102A43' -stroke none -draw 'roundrectangle 56,152 1172,856 12,12 roundrectangle 1201,152 1536,856 12,12' \
    -fill '#426789' -stroke none -draw 'roundrectangle 59,155 1169,853 9,9 roundrectangle 1204,155 1533,853 9,9' \
    "$tmp/desktop.png" -geometry +64+160 -composite \
    "$tmp/mobile.png" -geometry +1209+160 -composite \
    "$tmp/icon.png" -geometry +64+24 -composite \
    -font 'DejaVu-Sans-Bold' -pointsize 39 -fill '#F4F8FD' -annotate +126+63 'Engineering Ops for Herdr' \
    -font 'DejaVu-Sans' -pointsize 21 -fill '#C9DDF1' -annotate +64+103 'Linear tickets, GitHub pull requests and CI, and live AI agent status across desktop and Android.' \
    -font 'DejaVu-Sans-Bold' -pointsize 17 -fill '#F1F6FC' -annotate +64+142 'DESKTOP  v0.4.6' -annotate +1209+142 'ANDROID  v0.1.25' \
    -font 'DejaVu-Sans' -pointsize 14 -fill '#D0E0F0' -annotate +64+878 'Read-only provider integrations  |  Authenticated SSH connection' \
    -gravity southeast -annotate +72+17 'Fictional demo illustrations. No live data.' \
    -strip -define png:compression-level=9 PNG24:"$out"
