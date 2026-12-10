"""Build interim (provisional) lore records for pilot creatures.

Inputs: 5etools fluff/adventure JSON (downloaded copies), FR wiki API parse JSON (wikitext),
phase0 pilot statblock pins, curated paraphrased facts in facts.py.
Output: <out>/<slug>.lore.json + <slug>.lore.md, plus index.json.
Every fact carries status provisional_lore and its source, so a later knowledge base can replace it.
"""
import json, hashlib, sys, os, re, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib
_F = importlib.import_module(os.environ.get("LORE_FACTS", "facts"))
SOURCES, CREATURES, FR, ET = _F.SOURCES, _F.CREATURES, _F.FR, _F.ET
from cites import section_cites
from flat import walk

FLUFF_DIR, ADV_DIR, WIKI_DIR, PINS, OUT = sys.argv[1:6]
RETRIEVED = getattr(_F, "RETRIEVED", "2026-12-06")
os.makedirs(OUT, exist_ok=True)

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
pins = json.load(open(PINS))

def fluff_entry(book, name):
    p = f"{FLUFF_DIR}/fluff-bestiary-{book.lower()}.json"
    for e in json.load(open(p))["monsterFluff"]:
        if e["name"] == name: return e
    return None

CATS = ["appearance", "scale", "behaviour", "habitat", "ecology", "society", "variants", "uses", "history"]
index = []
for slug, c in CREATURES.items():
    sources = {}
    for sid, s in SOURCES.items():
        d = dict(s); d["id"] = sid
        sub = "adventure" if s["kind"] == "5etools_adventure" else "bestiary"
        path = f"{ADV_DIR if sub=='adventure' else FLUFF_DIR}/{s['file']}"
        d["url"] = f"{ET}{sub}/{s['file']}"; d["file_sha256"] = sha(path); d["retrieved"] = RETRIEVED
        d["licence_note"] = "WotC text via 5etools; paraphrased for private non-commercial ASOT use"
        sources[sid] = d
    sources["statblock-pins"] = {"id": "statblock-pins", "kind": "statblock_pin", "file": getattr(_F, "PINS_FILE", "/mnt/project-files/phase0/pilot_statblock_pins.json"),
                                 "note": "Dnd-Engine 5etools bestiary snapshot 2025-11-12, pinned by sha256"}
    wiki_cites = {}
    for page in c["wiki"]:
        raw = json.load(open(f"{WIKI_DIR}/{page}.json"))["parse"]
        if isinstance(raw.get("wikitext"), dict): raw["wikitext"] = raw["wikitext"].get("*", "")
        wiki_cites[page] = section_cites(raw["wikitext"])
        sources[f"wiki-{page}"] = {"id": f"wiki-{page}", "kind": "fr_wiki", "title": raw["title"], "url": FR + page,
            "revid": raw.get("revid"), "permalink": f"{FR[:-5]}index.php?oldid={raw.get('revid')}",
            "retrieved": RETRIEVED, "licence_note": "Fandom text CC BY-SA; facts paraphrased, not copied"}
    # fluff presence per pinned statblock
    fluff_status = []
    for book, name in c["fluff"]:
        e = fluff_entry(book, name); out = []
        if e: walk(e.get("entries", []), out)
        fluff_status.append({"book": book, "name": name, "present": bool(e), "chars": len(" ".join(out)),
                             "images": [i.get("href", {}).get("path") for i in (e or {}).get("images", [])]})
    facts = []
    for i, (cat, text, sid, loc) in enumerate(c["facts"], 1):
        src = sources[sid]
        prov = {"status": "provisional_lore", "source_id": sid, "locator": loc,
                "source_url": src.get("permalink") or src.get("url"), "edition": src.get("edition")}
        if sid.startswith("wiki-"):
            page = sid[5:]; secs = wiki_cites[page]
            keys = [k.strip() for k in re.split(r"[+,/]| and ", loc) if k.strip()]
            under = []
            for k in keys:
                for sk, v in secs.items():
                    if sk.lower() == k.lower() or (k.lower() == "infobox" and sk == "Lead"):
                        under += [x for x in v if x not in under]
            prov["edition"] = "mixed (see underlying_cites)"
            prov["underlying_cites"] = under
        facts.append({"id": f"{slug}.lore.{i:02d}", "category": cat, "text": text, "provenance": prov})
    conflicts = []
    for cf in c["conflicts"]:
        t, claims = cf[0], cf[1]
        res = cf[2] if len(cf) > 2 else {"status": "unresolved", "decision": "note only"}
        conflicts.append({"topic": t, "claims": [{"text": x, "source_id": s} for x, s in claims], "resolution": res})
    cov = {k: sorted({f["provenance"]["source_id"] for f in facts if f["category"] == k}) for k in CATS}
    rec = {
        "format": "asot.creature_lore_interim", "schema_version": "0.1.0", "generated": RETRIEVED,
        "creature": c["name"], "slug": slug, "index_id": c["index_id"],
        "lore_status": "provisional_lore",
        "replace_policy": "Every fact is provisional. The knowledge base replaces facts by id or category; nothing here is canon for the bible until confirmed.",
        "statblock_pins": [p for p in pins if p["creature"].lower() == c["name"].lower()],
        "sources": list(sources[k] for k in sorted({f["provenance"]["source_id"] for f in facts} | {cl["source_id"] for x in conflicts for cl in x["claims"]})),
        "fluff_presence": fluff_status,
        "facts": facts, "conflicts": conflicts, "coverage": cov,
        "gaps": [k for k, v in cov.items() if not v], "notes": c.get("notes", []),
    }
    json.dump(rec, open(f"{OUT}/{slug}.lore.json", "w"), indent=1, ensure_ascii=False)
    # readable md
    L = [f"# {c['name']}: interim lore (provisional)", "",
         f"All facts below are **provisional_lore**, paraphrased, with source ids. Machine record: `{slug}.lore.json`.", ""]
    for k in CATS:
        fs = [f for f in facts if f["category"] == k]
        if not fs: continue
        L.append(f"## {k.capitalize()}")
        for f in fs: L.append(f"- {f['text']} `[{f['provenance']['source_id']}: {f['provenance']['locator']}]`")
        L.append("")
    if conflicts:
        L.append("## Conflicts")
        for x in conflicts:
            r = x["resolution"]
            tail = f" **Decided ({r['by']}, {r['date']}):** {r['decision']}" if r["status"] == "decided" else " _(unresolved)_"
            L.append(f"- **{x['topic']}**: " + " / ".join(f"{cl['text']} `[{cl['source_id']}]`" for cl in x["claims"]) + tail)
        L.append("")
    if rec["gaps"]: L += ["## Gaps", "- No lore found for: " + ", ".join(rec["gaps"]), ""]
    if rec["notes"]: L += ["## Notes"] + [f"- {n}" for n in rec["notes"]] + [""]
    L.append("## Sources")
    for s in rec["sources"]:
        L.append(f"- `{s['id']}`: {s.get('book') or s.get('title') or s.get('file')} {s.get('permalink') or s.get('url') or ''}".rstrip())
    open(f"{OUT}/{slug}.lore.md", "w").write("\n".join(L) + "\n")
    index.append({"slug": slug, "creature": c["name"], "facts": len(facts), "conflicts": len(conflicts),
                  "coverage": {k: len(v) for k, v in cov.items()}, "gaps": rec["gaps"],
                  "facts_by_source": {s: sum(1 for f in facts if f["provenance"]["source_id"] == s) for s in sorted({f["provenance"]["source_id"] for f in facts})}})
json.dump({"format": "asot.creature_lore_interim_index", "schema_version": "0.1.0", "generated": RETRIEVED, "creatures": index},
          open(f"{OUT}/index.json", "w"), indent=1)
for r in index: print(r["slug"], r["facts"], r["conflicts"], r["gaps"], r["facts_by_source"])
