import sys,re,os,json,urllib.request,urllib.error
base,out=sys.argv[1],sys.argv[2]
os.makedirs(out,exist_ok=True)
def get(path):
    req=urllib.request.Request(base+path,headers={"User-Agent":"snap/1.0"})
    try:
        r=urllib.request.urlopen(req,timeout=60); return r.status,dict(r.headers),r.read()
    except urllib.error.HTTPError as e: return e.code,dict(e.headers),e.read()
st,h,sm=get("/sitemap.xml")
paths=[re.sub(r"^https?://[^/]+","",u) or "/" for u in re.findall(r"<loc>([^<]+)</loc>",sm.decode())]
extra=["/","/sitemap.xml","/rss","/api/posts","/robots.txt","/articles","/learn","/learn/andrea","/learn/andrea/order_in_italian","/learn/andrea/say_farewell","/legal","/more","/more/faq","/more/news","/downloads","/components","/of/german-pronunciation","/of/learn-italian-like-you-are-there","/of/rachellasse","/of/simplitalian","/of/youritalianfriends","/this-does-not-exist","/articles/not-a-real-article"]
seen=[]
for p in paths+extra:
    if p not in seen: seen.append(p)
idx={}
for p in seen:
    st,h,b=get(p)
    fn=re.sub(r"[^A-Za-z0-9._-]","_",p.strip("/")) or "_root"
    open(os.path.join(out,fn),"wb").write(b)
    idx[p]={"file":fn,"status":st,"ctype":h.get("Content-Type") or h.get("content-type"),"headers":{k.lower():v for k,v in h.items() if k.lower() in("x-robots-tag","content-security-policy","permissions-policy","x-frame-options","cache-control","strict-transport-security","referrer-policy","x-content-type-options")}}
json.dump(idx,open(os.path.join(out,"_index.json"),"w"),indent=1)
print(len(seen),"paths;",sum(1 for v in idx.values() if v["status"]==200),"returned 200")
