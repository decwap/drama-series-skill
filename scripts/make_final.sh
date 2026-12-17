#!/bin/bash
# Final film: intro (recap + title) + the edited episode + the 4.2 s ending card (0.6 s crossfade).
# usage: make_final.sh <intro.mp4 or "none"> <edited episode mp4> <end_bg.png> <end_text.png> <out.mp4>
#   episode 1 has no recap: pass "none" and put the title in front yourself, or make an intro of the title alone.
# Every video branch gets settb=AVTB,fps=24 (in that order), or the crossfade fails.
set -e
I=$1; E=$2; BG=$3; TX=$4; OUT=$5
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$E")
OFF=$(python3 -c "print(round($D-0.6,3))"); AF=$(python3 -c "print(round($D-0.7,3))"); AT=$(python3 -c "print(round($D-0.6+4.2,3))")
END="[2:v]zoompan=z='min(zoom+0.0006,1.07)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=101:s=1080x1920:fps=24,format=rgba[zb];\
[3:v]format=rgba,fade=t=in:st=0.5:d=0.7:alpha=1[tx];\
[zb][tx]overlay=0:0:shortest=1,format=yuv420p,setsar=1,trim=duration=4.2,fade=t=out:st=3.7:d=0.5,settb=AVTB,fps=24[end];\
[1:v]scale=1080:1920:flags=lanczos,format=yuv420p,setsar=1,settb=AVTB,fps=24[e];\
[e][end]xfade=transition=fade:duration=0.6:offset=$OFF[x];\
[1:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=out:st=$AF:d=0.7,apad,atrim=duration=$AT[xa]"
if [ "$I" = "none" ]; then
  ffmpeg -hide_banner -loglevel error -y -f lavfi -t 0.04 -i color=c=black:s=1080x1920:r=24 -i "$E" -i "$BG" -loop 1 -framerate 24 -t 4.2 -i "$TX" \
   -filter_complex "$END" -map "[x]" -map "[xa]" -c:v libx264 -crf 18 -preset medium -r 24 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
else
  ffmpeg -hide_banner -loglevel error -y -i "$I" -i "$E" -i "$BG" -loop 1 -framerate 24 -t 4.2 -i "$TX" \
   -filter_complex "[0:v]format=yuv420p,setsar=1,settb=AVTB,fps=24[iv];[0:a]aformat=sample_rates=48000:channel_layouts=stereo[ia];$END;[iv][ia][x][xa]concat=n=2:v=1:a=1[v][a]" \
   -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -r 24 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
fi
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
