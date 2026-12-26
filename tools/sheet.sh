# review sheet of stills. usage: VID=video.mp4 sheet.sh out.jpg cols t1 t2 ...
o=$1; c=$2; shift 2; d=$(mktemp -d); i=0
for t in "$@"; do ffmpeg -v error -y -ss $t -i $VID -frames:v 1 -vf "scale=300:-1,drawtext=text='$t':fontcolor=yellow:fontsize=24:box=1:boxcolor=black:x=4:y=4" $d/$(printf %02d $i).png; i=$((i+1)); done
ffmpeg -v error -y -i $d/%02d.png -vf tile=${c}x$(( (i+c-1)/c )) -frames:v 1 $o
