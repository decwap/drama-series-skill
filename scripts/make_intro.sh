#!/bin/bash
# Recap + title for episode N (from episode 2 on).
# usage: make_intro.sh <previous final film> "<a:b a:b ...>" <cards dir with previously.png and title.png> <out dir>
#   segments are start:end seconds in the previous FINAL film (its own intro included): proof, big line, cliffhanger last.
# writes <out>/recap.mp4 and <out>/intro.mp4 (previously 1.6 s, recap, 0.35 s black, title 2.5 s), 1080x1920, 24 fps.
set -e
E=$1; SEGS=$2; C=$3; O=$4
mkdir -p "$O"; cd "$O"
i=0; list=""; conc=""
for s in $SEGS; do a=${s%:*}; b=${s#*:}; d=$(python3 -c "print(round($b-$a,3))")
  ffmpeg -hide_banner -loglevel error -y -ss $a -t $d -i "$E" -vf "scale=1080:1920,fps=24,format=yuv420p,setsar=1" \
    -af "aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.08,afade=t=out:st=$(python3 -c "print(round($d-0.1,3))"):d=0.1" \
    -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k seg$i.mp4
  list="$list -i seg$i.mp4"; conc="$conc[$i:v][$i:a]"; i=$((i+1)); done
TOT=$(python3 -c "print(sum(float(s.split(':')[1])-float(s.split(':')[0]) for s in '$SEGS'.split()))")
ffmpeg -hide_banner -loglevel error -y $list -filter_complex "${conc}concat=n=$i:v=1:a=1[v][a];[v]fade=t=out:st=$(python3 -c "print(round($TOT-0.45,3))"):d=0.45[v2];[a]afade=t=out:st=$(python3 -c "print(round($TOT-0.55,3))"):d=0.5[a2]" \
  -map "[v2]" -map "[a2]" -c:v libx264 -crf 18 -preset medium -r 24 -c:a aac -b:a 192k recap.mp4
ffmpeg -hide_banner -loglevel error -y \
 -loop 1 -framerate 24 -t 1.6 -i "$C/previously.png" -f lavfi -t 1.6 -i anullsrc=r=48000:cl=stereo \
 -i recap.mp4 \
 -f lavfi -t 0.35 -i color=c=black:s=1080x1920:r=24 -f lavfi -t 0.35 -i anullsrc=r=48000:cl=stereo \
 -loop 1 -framerate 24 -t 2.5 -i "$C/title.png" -f lavfi -t 2.5 -i anullsrc=r=48000:cl=stereo \
 -filter_complex "[0:v]scale=1080:1920,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.3,fade=t=out:st=1.25:d=0.35,fps=24[p];[2:v]format=yuv420p,setsar=1,fps=24[r];[3:v]format=yuv420p,setsar=1[k];[5:v]scale=1080:1920,format=yuv420p,setsar=1,fade=t=in:st=0:d=0.4,fade=t=out:st=2.0:d=0.5,fps=24[t];[2:a]aformat=sample_rates=48000:channel_layouts=stereo[ra];[p][1:a][r][ra][k][4:a][t][6:a]concat=n=4:v=1:a=1[v][a]" \
 -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -r 24 -pix_fmt yuv420p -c:a aac -b:a 192k intro.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 recap.mp4 intro.mp4
