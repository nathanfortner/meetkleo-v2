import sys,re,json,os,html
A,B=sys.argv[1],sys.argv[2]
ia,ib=json.load(open(A+"/_index.json")),json.load(open(B+"/_index.json"))
def feats(t):
    f={}
    t0=t
    f["jsonld"]=[]
    for m in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',t,flags=re.S):
        try: f["jsonld"].append(json.dumps(json.loads(m),sort_keys=True))
        except Exception: f["jsonld"].append("RAW:"+re.sub(r"\s+"," ",m))
    f["jsonld"].sort()
    t=re.sub(r"<!--.*?-->","",t,flags=re.S)
    f["title"]=re.findall(r"<title[^>]*>(.*?)</title>",t,flags=re.S)
    metas=[]
    for m in re.findall(r"<meta\b[^>]*>",t):
        k=re.search(r'(?:name|property|http-equiv)="([^"]*)"',m); c=re.search(r'content="([^"]*)"',m)
        if k: metas.append((k.group(1),html.unescape(c.group(1)) if c else ""))
    f["meta"]=sorted(metas)
    f["links"]=sorted((re.search(r'rel="([^"]*)"',m).group(1),html.unescape(re.search(r'href="([^"]*)"',m).group(1))) for m in re.findall(r"<link\b[^>]*>",t) if re.search(r'rel="([^"]*)"',m) and re.search(r'href="([^"]*)"',m) and "/_app/" not in m and "modulepreload" not in m)
    head,_,body=t.partition("<body")
    body=re.sub(r"<script\b.*?</script>","",body,flags=re.S)
    body=re.sub(r"<style\b.*?</style>","",body,flags=re.S)
    f["headings"]=[(h,re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>","",x))).strip()) for h,x in re.findall(r"<(h[1-6])\b[^>]*>(.*?)</\1>",body,flags=re.S)]
    f["a"]=[html.unescape(x) for x in re.findall(r'<a\b[^>]*?href="([^"]*)"',body)]
    f["img"]=[(html.unescape(s),) for s in re.findall(r'<img\b[^>]*?src="([^"]*)"',body)]
    f["alt"]=sorted(html.unescape(s) for s in re.findall(r'<img\b[^>]*?alt="([^"]*)"',body))
    f["audio"]=[html.unescape(x) for x in re.findall(r'<(?:audio|source)\b[^>]*?src="([^"]*)"',body)]
    f["naudio"]=len(re.findall(r"<audio\b",body))
    f["iframe_video"]=re.findall(r'<(?:iframe|video)\b[^>]*?src="([^"]*)"',body)
    f["tags"]={k:len(re.findall(r"<"+k+r"\b",body)) for k in ("p","li","ul","ol","table","tr","td","th","blockquote","strong","em","button","section","article","nav","footer","header","svg")}
    txt=re.sub(r"<[^>]+>"," ",body); txt=re.sub(r"\s+"," ",html.unescape(txt)).strip()
    f["text"]=txt
    f["lang"]=re.findall(r"<html[^>]*>",t0)[:1]
    return f
bad=0
for p in ia:
    a,b=ia[p],ib.get(p)
    if not b: print("MISSING",p); bad+=1; continue
    d=[]
    if a["status"]!=b["status"]: d.append(f"status {a['status']}->{b['status']}")
    if (a["ctype"] or "").split(";")[0]!=(b["ctype"] or "").split(";")[0]: d.append(f"ctype {a['ctype']}->{b['ctype']}")
    for k in set(a["headers"])|set(b["headers"]):
        if a["headers"].get(k)!=b["headers"].get(k): d.append(f"hdr {k}: {a['headers'].get(k)!r:.60}->{b['headers'].get(k)!r:.60}")
    ta=open(os.path.join(A,a["file"]),encoding="utf8",errors="replace").read(); tb=open(os.path.join(B,b["file"]),encoding="utf8",errors="replace").read()
    if "html" in (a["ctype"] or ""):
        fa,fb=feats(ta),feats(tb)
        for k in fa:
            if fa[k]!=fb[k]:
                if k=="text":
                    import difflib
                    wa,wb=fa[k].split(),fb[k].split()
                    sm=difflib.SequenceMatcher(None,wa,wb,autojunk=False)
                    ch=[(" ".join(wa[i1:i2])[:80]," ".join(wb[j1:j2])[:80]) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag!="equal"]
                    d.append(f"text {len(wa)}w->{len(wb)}w, {len(ch)} changes e.g. {ch[:3]}")
                elif isinstance(fa[k],list):
                    sa,sb=[x for x in fa[k] if x not in fb[k]],[x for x in fb[k] if x not in fa[k]]
                    d.append(f"{k}: {len(fa[k])}->{len(fb[k])} removed={str(sa[:3])[:240]} added={str(sb[:3])[:240]}" + ("" if sa or sb else " (order only)"))
                else: d.append(f"{k}: {str(fa[k])[:150]} -> {str(fb[k])[:150]}")
    else:
        if ta!=tb:
            la,lb=ta.splitlines(),tb.splitlines()
            df=[(x,y) for x,y in zip(la,lb) if x!=y]
            d.append(f"body differs: {len(ta)}->{len(tb)} bytes, {len(df)} lines e.g. {str(df[:2])[:300]}")
    if d:
        bad+=1; print("DIFF",p); [print("    ",x[:260]) for x in d]
print(f"{len(ia)} paths compared, {bad} with differences")
