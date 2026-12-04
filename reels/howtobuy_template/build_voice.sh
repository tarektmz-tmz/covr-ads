#!/bin/bash
# Build the full voice track for a "5 steps to buy your <Model>" video.
# Usage: build_voice.sh title.wav click.wav step3.wav out.wav [INTRO_ms=2400]
#   title.wav : "5 steps to buy your <Model>"            (from the one HeyGen call, ~1.6 s)
#   click.wav : "We will click on <Model>."               (max 1.25 s)
#   step3.wav : "Step 3: we will use the filter and choose <X>. ..."   (max 5.4 s)
# Generic lines (step 1, 2, 4, 5) come from voice/. Offsets match the timings in rec_watch.js.
set -e
D="$(cd "$(dirname "$0")" && pwd)"; P=${5:-2400}
ffmpeg -v error -y -i "$1" -i "$D/voice/generic_steps.wav" -i "$D/voice/step2.wav" -i "$2" -i "$3" -filter_complex "\
[1:a]aresample=44100,aformat=channel_layouts=mono,asplit=3[v1][v2][v3];\
[2:a]aresample=44100,aformat=channel_layouts=mono[w];\
[0:a]aresample=44100,aformat=channel_layouts=mono,adelay=150[a0];\
[3:a]aresample=44100,aformat=channel_layouts=mono,adelay=$((P+7950))[a3];\
[4:a]aresample=44100,aformat=channel_layouts=mono,adelay=$((P+9200))[a4];\
[v1]atrim=0:2.28,asetpts=PTS-STARTPTS,adelay=$P[a1];\
[w]atrim=0:4.85,asetpts=PTS-STARTPTS,afade=t=out:st=4.7:d=0.15,adelay=$((P+3000))[a2];\
[v2]atrim=8.62:12.78,asetpts=PTS-STARTPTS,adelay=$((P+14654))[a5];\
[v3]atrim=12.78,asetpts=PTS-STARTPTS,adelay=$((P+19920))[a6];\
[a0][a1][a2][a3][a4][a5][a6]amix=inputs=7:normalize=0:duration=longest,apad" -t $(python3 -c "print($P/1000+26.0)") "$4"
