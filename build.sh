#!/usr/bin/env bash
# Usage: ./build.sh [start-second]   Rebuilds the loop from source/fireplace.mp4 and zips the add-on.
set -euo pipefail
cd "$(dirname "$0")"

start="${1:-180}"
addon=screensaver.fireplace
res="$addon/resources"
video=source/fireplace.mp4
version=$(sed -n 's/.*<addon .*version="\([^"]*\)".*/\1/p' "$addon/addon.xml")
zip="$addon-$version.zip"

# Kodi keeps every frame in memory and truncates animations at about 91 MB:
# 640 x 360 x 4 bytes x 75 frames = 69 MB.
# The last second crossfades into the first so the loop has no visible jump.
ffmpeg -v error -y -ss "$start" -t 7 -i "$video" -an -filter_complex "
  [0:v]fps=12.5,scale=640:360:flags=lanczos,split[a][b];
  [a]trim=start=1,setpts=PTS-STARTPTS,fps=12.5[body];
  [b]trim=end=1,setpts=PTS-STARTPTS,fps=12.5[head];
  [body][head]xfade=transition=fade:duration=1:offset=5,split[x][y];
  [x]palettegen=stats_mode=full[p];
  [y][p]paletteuse=dither=bayer:bayer_scale=4" \
  -frames:v 75 -loop 0 "$res/skins/Default/media/fireplace.gif" &
gif=$!
ffmpeg -v error -y -ss "$start" -i "$video" -frames:v 1 -vf "crop=600:600:300:120,scale=512:512" "$res/icon.png"
ffmpeg -v error -y -ss "$start" -i "$video" -frames:v 1 -q:v 3 "$res/fanart.jpg"
wait "$gif"

rm -f "$addon"*.zip
zip -qr "$zip" "$addon" -x '*/__pycache__/*' '*.pyc'
ls -lh "$zip"
