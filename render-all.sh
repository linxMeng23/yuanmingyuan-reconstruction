#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
w="${W:-3840}"; h="${H:-2160}"; export XDG_CACHE_HOME="$PWD/.cache" FONTCONFIG_FILE=/etc/fonts/fonts.conf OPENBLAS_NUM_THREADS=1 
export LP_NUM_THREADS="${LP_NUM_THREADS:-5}" ENC_THREADS="${ENC_THREADS:-2}" CRF="${CRF:-18}" PRESET="${PRESET:-veryfast}" TITLES=1
mkdir -p shots
python titles.py
case "${1:-all}" in
  0) python render.py "$w" "$h" 0 0 768 shots/00.mp4;;
  1) python render.py "$w" "$h" 1 768 1248 shots/01.mp4;;
  2) python render.py "$w" "$h" 2 1248 1656 shots/02.mp4;;
  3) python render.py "$w" "$h" 3 1656 2220 shots/03.mp4;;
  all) for shot in 0 1 2 3;do bash render-all.sh "$shot"; done;bash render-all.sh finish;;
  finish)
    python score.py
    # Keep boundaries on the exact 24 fps grid despite segment edit lists.
    printf "file 'shots/00.mp4'\nduration 32\nfile 'shots/01.mp4'\nduration 20\nfile 'shots/02.mp4'\nduration 17\nfile 'shots/03.mp4'\nduration 23.5\n" > shots.txt
    ffmpeg -hide_banner -loglevel error -y -f concat -safe 0 -i shots.txt -i yuanmingyuan-original-score.wav \
      -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 224k -af 'volume=2.3dB,alimiter=limit=0.87:level=0:latency=1' \
      -movflags +faststart+negative_cts_offsets -video_track_timescale 24000 -metadata title='万园之园｜一场时间逆行' \
      -metadata comment='Study and historical garden are interpreted procedural reconstructions, not measured replicas.' "万园之园-圆明园-4K.mp4"
  ;;
esac
