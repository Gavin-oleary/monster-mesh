import json,re,sys
def tag(s): return re.sub(r"\{@\w+ ([^}|]*)(\|[^}]*)?\}", r"\1", s)
def walk(e,out,d=0):
    if isinstance(e,str): out.append("  "*d+tag(e)); return
    if isinstance(e,list):
        for x in e: walk(x,out,d)
        return
    if isinstance(e,dict):
        if e.get("type")=="table":
            out.append("  "*d+"TABLE "+e.get("caption","")+" | "+" / ".join(e.get("colLabels",[])))
            for r in e["rows"]: out.append("  "*d+" - "+" | ".join(tag(str(c)) for c in r))
            return
        if e.get("name"): out.append("  "*d+"## "+e["name"])
        for k in ("entries","items","entry"):
            if k in e: walk(e[k],out,d+1)
        if e.get("by"): out.append("  "*d+"  -- "+e["by"])
def get(b,n):
    for e in json.load(open(f"/tmp/dl/fluff/fluff-bestiary-{b}.json"))["monsterFluff"]:
        if e["name"]==n: return e
if __name__=="__main__":
    for arg in sys.argv[1:]:
        b,n=arg.split(":"); e=get(b,n); out=[]; walk(e.get("entries",[]),out); print("=====",arg); print("\n".join(out))
