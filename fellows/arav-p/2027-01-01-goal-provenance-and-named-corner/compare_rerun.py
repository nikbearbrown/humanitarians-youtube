import json
a=json.load(open("2026-11-12-goal-extraction-bug/tracks.json")); b=json.load(open("2027-01-01-goal-provenance-and-named-corner/tracks_rerun.json"))
for o,n in (("1","cube"),("2","box floor")):
    d=[max(abs(x["cx"]-y["cx"]),abs(x["cy"]-y["cy"])) for x,y in zip(a[o],b[o]) if x["cx"] is not None and y["cx"] is not None]
    print(n,"frames",len(a[o]),len(b[o]),"compared",len(d),"max centroid diff px %.3f"%max(d))
