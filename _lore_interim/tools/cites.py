import re,json,sys
def section_cites(wt):
    named={}
    for m in re.finditer(r'<ref name="?([^">/]+)"?\s*>(.*?)</ref>',wt,re.S): named[m.group(1).strip()]=m.group(2)
    secs={};cur="Lead"
    for line in wt.split("\n"):
        h=re.match(r'^(=+)\s*(.*?)\s*\1\s*$',line)
        if h: cur=h.group(2); continue
        for m in re.finditer(r'<ref(?: name="?([^">/]+)"?)?\s*(/>|>(.*?)</ref>)',line):
            body=m.group(3) or named.get((m.group(1) or "").strip(),"")
            c=re.search(r'\{\{Cite ([^|}]+)',body or "")
            if c:
                secs.setdefault(cur,[])
                v=c.group(1).replace("book/","").strip()
                if v not in secs[cur]: secs[cur].append(v)
    return secs
if __name__=="__main__":
    out={}
    for p in sys.argv[1:]:
        out[p]=section_cites(open(f"/tmp/work/{p}.wiki").read())
    json.dump(out,open("/tmp/work/section_cites.json","w"),indent=1)
    for p,s in out.items():
        print("##",p)
        for k,v in s.items(): print("  ",k,":",v)
