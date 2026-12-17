#!/bin/bash
# Put one sharpened (1080p) scene clip into the edit with its ORIGINAL sound, frame for frame.
# usage: hd_swap.sh <edit dir holding c<n>.mp4> <n> <url of the sharpened clip>
# keeps the 480p original in <edit>/sd/, writes <edit>/hd/c<n>.mp4 and prints both frame counts (they must match).
# then: cp hd/c<n>.mp4 c<n>.mp4, re-render the edit in full (not sound-only), rebuild the final film.
set -e
cd "$1"; n=$2; url=$3
mkdir -p hd sd
[ -f sd/c$n.mp4 ] || cp c$n.mp4 sd/c$n.mp4
curl -sf -o hd/raw_c$n.mp4 "$url"
ffmpeg -hide_banner -loglevel error -y -i hd/raw_c$n.mp4 -i sd/c$n.mp4 -map 0:v:0 -map 1:a:0 \
  -vf "scale=1080:1920:flags=lanczos,setsar=1,fps=24" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p \
  -c:a copy -shortest hd/c$n.mp4
a=$(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 sd/c$n.mp4)
b=$(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 hd/c$n.mp4)
echo "c$n frames before=$a after=$b size=$(ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 hd/c$n.mp4)"
