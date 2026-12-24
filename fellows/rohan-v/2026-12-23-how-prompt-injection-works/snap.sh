#!/usr/bin/env bash
# Snapshot HyperFrames compositions of one reel at fractions of each beat. Usage: REEL=<dir> ONLY="B01-l.html" FR=0.3,0.6 bash snap.sh
cd "$(dirname "$0")/$REEL/hyperframes" || exit 1
export TEMP=D:/Rohan/Claude/HyperFrames/tmp TMP=D:/Rohan/Claude/HyperFrames/tmp HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_NO_TELEMETRY=1
for f in ${ONLY:-B0?-?.html}; do
  n=${f%.html}; b=${n%-?}
  D=$(python -c "import json;print([x['actual_duration_s'] for x in json.load(open('../beat_sheet.json',encoding='utf-8'))['beats'] if x['beat_id']=='$b'][0])")
  AT=$(FR="${FR:-0.35,0.62,0.95}" python -c "import os;d=$D;print(','.join(f'{d*float(x):.2f}' for x in os.environ['FR'].split(',')))")
  cp "$f" index.html  # one copy per reel, so aspects of one reel run in turn
  rm -rf ../_snap/$n
  npx.cmd --no-install hyperframes snapshot --at $AT -o ../_snap/$n --no-end > ../_snap_$n.log 2>&1 || echo "snapshot failed $n"
done
echo SNAPS-DONE
