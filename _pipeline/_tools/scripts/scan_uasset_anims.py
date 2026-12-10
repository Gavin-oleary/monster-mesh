"""Read-only scan of a UE Content folder: find AnimSequence / Skeleton / SkeletalMesh assets by reading
each .uasset's header name table (no editor). Writes CSV + JSON summary.
python scan_uasset_anims.py <content_dir> <out_prefix>"""
import csv, json, os, re, sys
from collections import defaultdict
root, out = sys.argv[1], sys.argv[2]
CLASSES = [b"AnimSequence", b"Skeleton", b"SkeletalMesh", b"AnimMontage", b"BlendSpace", b"BlendSpace1D"]
pathre = re.compile(rb"/Game/[A-Za-z0-9_/\-\. ]+")
rows = []
for dp, dn, fn in os.walk(root):
    dn[:] = [d for d in dn if not d.startswith("__External")]
    for f in fn:
        if not f.endswith(".uasset"): continue
        p = os.path.join(dp, f)
        try:
            with open(p, "rb") as h: b = h.read(96 * 1024)
        except OSError: continue
        # class names appear as null-terminated FName entries
        cls = None
        for c in CLASSES:
            if re.search(rb"\x00" + c + rb"\x00", b): cls = c.decode(); break
        if cls is None: continue
        if cls == "Skeleton" and not re.search(rb"\x00Skeleton\x00", b[:4096*8]): pass
        skel = ""
        if cls in ("AnimSequence", "AnimMontage", "BlendSpace", "BlendSpace1D", "SkeletalMesh"):
            cands = [m.decode(errors="ignore") for m in pathre.findall(b)]
            sk = [c for c in cands if re.search(r"(skel|Skel|SKEL)", c.split("/")[-1])]
            skel = sk[0] if sk else ""
        rel = os.path.relpath(p, root).replace("\\", "/")
        rows.append({"pack": rel.split("/")[0], "asset": rel[:-7], "class": cls, "skeleton": skel, "bytes": os.path.getsize(p)})
with open(out + ".csv", "w", newline="", encoding="utf-8") as h:
    w = csv.DictWriter(h, fieldnames=["pack", "asset", "class", "skeleton", "bytes"]); w.writeheader(); w.writerows(rows)
summ = defaultdict(lambda: defaultdict(int))
for r in rows: summ[r["pack"]][r["class"]] += 1
json.dump(summ, open(out + "_summary.json", "w"), indent=1)
print("assets", len(rows)); [print(k, dict(v)) for k, v in sorted(summ.items())]
