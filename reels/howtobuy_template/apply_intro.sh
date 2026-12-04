# usage: apply_intro.sh intro.mp4 full.mp4 out.mp4 INTRO_SECONDS  (swap the static title card for the animated one)
ffmpeg -v error -y -i "$1" -i "$2" -filter_complex "[1:v]trim=start=$4,setpts=PTS-STARTPTS[b];[0:v][b]concat=n=2:v=1:a=0[v]" -map "[v]" -map 1:a -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart "$3"
