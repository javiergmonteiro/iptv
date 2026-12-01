import json, re, urllib.request
def get(u,h=None):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers=h or {"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0 Safari/537.36","accept":"application/dns-json"}),timeout=20).read(3000000).decode("utf-8","ignore")
    except Exception as e: return f"ERROR {e!r}"
out=[]
r=get("https://rdap.verisign.com/com/v1/domain/bozztv.com",{"User-Agent":"Mozilla/5.0"})
try:
    j=json.loads(r); out.append("RDAP status: "+str(j.get("status"))); out.append("RDAP events: "+str([(e['eventAction'],e['eventDate']) for e in j.get('events',[])]))
except Exception: out.append("RDAP raw: "+r[:300])
out.append("google bozztv: "+get('https://dns.google/resolve?name=lbgo.bozztv.com&type=A')[:200])
for u in ["https://ssh101.com/live/myevent2025","https://ssh101.com/live/magicplus","https://ssh101.com/"]:
    h=get(u,{"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0 Safari/537.36"})
    out.append(f"== {u} len={len(h)} {h[:100]!r}" if h.startswith("ERROR") else f"== {u} len={len(h)}")
    for x in sorted(set(re.findall(r'https?://[^\s"\'<>\\&]+\.m3u8',h)))[:6]: out.append("  m3u8: "+x)
    dom={}
    for x in re.findall(r'https?%3A%2F%2F([^%]+)%2F|https?://([^/"\'\s<>]+)',h):
        d=x[0] or x[1]; dom[d]=dom.get(d,0)+1
    out.append("  dominios: "+", ".join(f"{d}({n})" for d,n in sorted(dom.items(),key=lambda x:-x[1])[:12]))
    for m in list(re.finditer(r'data-id="myevent2025"',h))[:1]: out.append("  ctx: "+h[max(0,m.start()-400):m.end()+100].replace("\n"," "))
open("busqueda_yt.txt","w").write("\n".join(out)+"\n")
