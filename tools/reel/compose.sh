#!/usr/bin/env bash
# Demo promo Reel (9:16, 30s) — bg + phone screen recording + captions + hook + end card + music
# ব্যবহার (tools/reel থেকে, /tmp/reel-এ কাজ):
#   python3 capture_phone.py <demo> screen.mp4   # 20s phone recording (15fps)
#   python3 stage.py                              # bg.png frame.png hook.png end.png cap0-3.png
#   python3 music.py && ffmpeg -i music.wav -af loudnorm=I=-14:TP=-1.5 music_n.wav
#   bash compose.sh out.mp4
set -e
OUT=${1:-reel.mp4}
SLIDE="if(lt(t\,3)\,1700\,if(lt(t\,3.7)\,1700*pow(1-(t-3)/0.7\,3)\,0))"
cap(){ echo "[$1:v]format=rgba,fade=t=in:st=$2:d=0.35:alpha=1,fade=t=out:st=$(python3 -c "print($3-0.3)"):d=0.3:alpha=1[c$1];"; }
ffmpeg -v error -y -loop 1 -t 30 -i bg.png -i screen.mp4 -loop 1 -t 30 -i frame.png -loop 1 -t 30 -i hook.png -loop 1 -t 30 -i end.png \
 -loop 1 -t 30 -i cap0.png -loop 1 -t 30 -i cap1.png -loop 1 -t 30 -i cap2.png -loop 1 -t 30 -i cap3.png -i music_n.wav -filter_complex "
[1:v]fps=30,scale=556:1203,crop=556:1161:0:0,setpts=PTS-STARTPTS+3/TB[scr];
[0:v]fps=30,format=yuv420p[b0];
[b0][scr]overlay=x=262:y='380+$SLIDE':eof_action=pass[b1];
[2:v]format=rgba[fr];[b1][fr]overlay=x=0:y='$SLIDE':shortest=1[b2];
$(cap 5 3.4 8.0)$(cap 6 8.2 13.0)$(cap 7 13.2 18.4)$(cap 8 18.6 22.8)
[b2][c5]overlay=0:'30*max(0\,1-(t-3.4)/0.35)':enable='between(t,3.4,8.0)'[b3];
[b3][c6]overlay=0:'30*max(0\,1-(t-8.2)/0.35)':enable='between(t,8.2,13.0)'[b4];
[b4][c7]overlay=0:'30*max(0\,1-(t-13.2)/0.35)':enable='between(t,13.2,18.4)'[b5];
[b5][c8]overlay=0:'30*max(0\,1-(t-18.6)/0.35)':enable='between(t,18.6,22.8)'[b6];
[3:v]format=rgba,fade=t=out:st=2.85:d=0.4:alpha=1[hk];[b6][hk]overlay=0:0:enable='lt(t,3.3)'[b7];
[4:v]format=rgba,fade=t=in:st=22.8:d=0.5:alpha=1[en];[b7][en]overlay=0:'40*max(0\,1-(t-22.8)/0.5)':enable='gte(t,22.8)'[v]" \
 -map "[v]" -map 9:a -t 30 -r 30 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
echo "reel ok: $OUT"
