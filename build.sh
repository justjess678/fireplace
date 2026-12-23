#!/usr/bin/env bash
# Usage: ./build.sh [start-second]   Rebuilds the loop from source/fireplace.mp4 and zips the add-on.
set -euo pipefail
cd "$(dirname "$0")"

start="${1:-10}"
addon=screensaver.fireplace
res="$addon/resources"
media="$res/skins/Default/media"
video=source/fireplace.mp4
version=$(sed -n 's/.*<addon .*version="\([^"]*\)".*/\1/p' "$addon/addon.xml")
zip="$addon-$version.zip"
full="scale=1920:1080:flags=lanczos"

# A full-screen still, with GIFs laid over the parts that move. This keeps 1080p
# within Kodi's limit of about 91 MB of decoded frames per animation.
ffmpeg -v error -y -ss "$start" -i "$video" -frames:v 1 -vf "$full" -q:v 2 "$media/background.jpg"

# loop name width height x y frames crossfade-seconds feathered-distance-from-edge
# Positions match fireplace.xml. The end of each loop crossfades into its start,
# and its edges fade into the still so no seam shows.
loop() {
  local name=$1 w=$2 h=$3 x=$4 y=$5 frames=$6 fade=$7 edge=$8 length offset
  length=$(awk "BEGIN { print $frames / 12.5 + $fade }")
  offset=$(awk "BEGIN { print $frames / 12.5 - $fade }")
  ffmpeg -v error -y -ss "$start" -t "$length" -i "$video" -i "$media/background.jpg" \
    -f lavfi -i "color=black:s=${w}x${h}:r=1:d=1,format=gray,geq=lum='clip(($edge)*255/32,0,255)',format=gbrp" \
    -filter_complex "
    [0:v]fps=12.5,$full,crop=$w:$h:$x:$y,split[a][b];
    [a]trim=start=$fade,setpts=PTS-STARTPTS,fps=12.5[body];
    [b]trim=end=$fade,setpts=PTS-STARTPTS,fps=12.5[head];
    [body][head]xfade=transition=fade:duration=$fade:offset=$offset,format=gbrp[moving];
    [1:v]crop=$w:$h:$x:$y,format=gbrp[still];
    [still][moving][2:v]maskedmerge,split[p1][p2];
    [p1]palettegen=stats_mode=full[p];
    [p2][p]paletteuse=dither=bayer:bayer_scale=4" \
    -frames:v "$frames" -loop 0 "$media/$name.gif"
}

# 1024 x 512 x 4 bytes x 40 frames = 84 MB; 800 x 192 x 4 x 100 = 61 MB.
loop flames 1024 512 640 0 40 0.5 'min(min(X,W-1-X),H-1-Y)'
loop embers 800 192 640 640 100 1 'min(min(X,W-1-X),min(Y,H-1-Y))'

ffmpeg -v error -y -i "$media/background.jpg" -vf "crop=900:900:600:0,scale=512:512:flags=lanczos" "$res/icon.png"
cp "$media/background.jpg" "$res/fanart.jpg"

rm -f "$addon"*.zip
zip -qr "$zip" "$addon" -x '*/__pycache__/*' '*.pyc'
ls -lh "$zip"
