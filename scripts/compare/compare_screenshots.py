import sys,os,json
from PIL import Image,ImageChops
A,B=sys.argv[1],sys.argv[2]
tot=bad=0
for vp in ("d","m"):
    for f in sorted(os.listdir(f"{A}/{vp}")):
        if not f.endswith(".png"): continue
        tot+=1
        pb=f"{B}/{vp}/{f}"
        if not os.path.exists(pb): print(vp,f,"MISSING"); bad+=1; continue
        a,b=Image.open(f"{A}/{vp}/{f}").convert("RGB"),Image.open(pb).convert("RGB")
        if a.size!=b.size:
            bad+=1; print(vp,f[:-4],"SIZE",a.size,"->",b.size); continue
        bbox=ImageChops.difference(a,b).point(lambda v:255 if v>24 else 0).convert("L").point(lambda v:255 if v else 0)
        n=sum(bbox.histogram()[255:]); pct=100*n/(a.size[0]*a.size[1])
        if pct>0.02: bad+=1; print(vp,f[:-4],"PIXELS %.2f%%"%pct,"box",bbox.getbbox())
    e=json.load(open(f"{B}/{vp}/_errors.json")); ea=json.load(open(f"{A}/{vp}/_errors.json"))
    for p,v in e.items():
        if v and v!=ea.get(p): print(vp,"JS ERRORS",p,v[:2])
print(tot,"screenshots compared;",bad,"differ")
