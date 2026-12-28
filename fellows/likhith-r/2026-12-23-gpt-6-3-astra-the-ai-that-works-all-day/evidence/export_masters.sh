#!/bin/bash
# export_masters.sh — clean masters for both aspects, GATE V on each, then the H-/V- channel names.
cd "$(dirname "$0")/../../../.." || exit 1
eval "$(/usr/libexec/path_helper)"; source .venv/bin/activate; export PATH="$PWD/.venv/bin:$PATH"
S=claude-hai-gpt-6-3-astra-persistent; R=youtube/brutalist/$S; E=$R/evidence
N=GPT63AstraTheAIThatWorksAllDay_LikhithR
one() { # reel height aspect prefix
  touch $E/.mark
  ./art final "$1" --height "$2" > $E/final$3.log 2>&1; rc=$?; echo "$3 art final $rc"; [ $rc -ne 0 ] && return 1
  J=$(find renders -maxdepth 1 -name '*.verified.json' -newer $E/.mark -name "*astra*"); [ "$(echo "$J" | grep -c .)" = 1 ] || { echo "$3 receipt not unique: $J"; return 1; }
  M=${J%.verified.json}.mp4; [ -f "$M" ] || { echo "no master $M"; return 1; }
  python runtime/qc/final_frame_check.py "$1" --mp4 "$M" > $E/gatev_master$3.log 2>&1; echo "$3 GATE V $?"; grep -i -E 'blocker|major' $E/gatev_master$3.log | head -4
  O=renders/$4-$N; [ -e $O.mp4 ] && { echo "$O exists, not replacing"; return 1; }
  mv "$M" $O.mp4; mv "$J" $O.verified.json
  python - "$O" <<'P'
import json,sys,hashlib,os
o=sys.argv[1]; j=o+'.verified.json'; d=json.load(open(j)); d['output']=os.path.abspath(o+'.mp4'); json.dump(d,open(j,'w'),indent=2)
print(o,d['status'],'sha match',hashlib.sha256(open(o+'.mp4','rb').read()).hexdigest()==d['sha256'])
P
  ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration -of csv=p=0 $O.mp4
  ffmpeg -y -loglevel error -i $O.mp4 -vf "fps=1/5,scale=-2:480,tile=6x2" -frames:v 1 $E/master$3.png
}
one $R 2160 16x9 H; one $R/vertical 3840 9x16 V; rm -f $E/.mark
