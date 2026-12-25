import hashlib,re,sys,datetime
from pathlib import Path
k=Path(__file__).resolve().parent.parent/"eval_kit_goal"
exp=dict((n,h) for h,n in re.findall(r"^([0-9a-f]{64})\s+(?:eval_kit_goal/)?(\S+)",(k/"FROZEN.md").read_text(),re.M))
ok=True
for n,h in exp.items():
    g=hashlib.sha256((k/n).read_bytes()).hexdigest(); ok&=(g==h); print(n,g[:12],"MATCH" if g==h else "MISMATCH")
print("FROZEN_OK" if ok else "FROZEN_FAIL", datetime.datetime.now().astimezone().isoformat()); sys.exit(0 if ok else 1)
