#!/bin/bash
# build_cut.sh h|v [BEAT…] — one aspect end to end: render (all or named beats), compile review cut, GATE T, label-free GATE V, frame sweep.
# Each step logs to evidence/ and its exit code is printed; a render failure stops the job.
cd "$(dirname "$0")/../../../.." || exit 1
eval "$(/usr/libexec/path_helper)"; source .venv/bin/activate; export PATH="$PWD/.venv/bin:$PATH"
R=youtube/brutalist/claude-hai-gpt-6-3-astra-persistent; E=$R/evidence
if [ "$1" = v ]; then T=$R/vertical; A=9x16; X="--height 3840"; else T=$R; A=16x9; X=""; fi
$E/render_one.sh "$@"; rc=$?; echo "$A render $rc"; [ $rc -ne 0 ] && exit 1
./art run $T $X > $E/run$A.log 2>&1; echo "$A art run $?"
python3 runtime/scripts/type_check.py $T > $E/typecheck$A.log 2>&1; echo "$A GATE T $?"
D=$(mktemp -d); for i in 00 01 02 03 04 05 06 07 08 09 10 11; do echo "file '$PWD/$T/media/B$i.mp4'"; done > $D/l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $D/l.txt -c copy $D/concat.mp4 && python3 runtime/qc/final_frame_check.py $T --mp4 $D/concat.mp4 > $E/gatev${A}_labelfree.log 2>&1; echo "$A label-free GATE V $?"
rm -r "$D"
python3 $E/sweep.py $T $T/_qc/sweep; echo "$A sweep $?"
