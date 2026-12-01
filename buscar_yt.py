import re, urllib.request, collections
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0 Safari/537.36"}
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25); return r.geturl(), r.read(3000000).decode("utf-8","ignore")
    except Exception as e: return u, f"ERROR {e!r}"
out=[]
for u in ["https://gia.tv/","https://www.gia.tv/","https://gia.tv/channels","https://gia.tv/live"]:
    f,h=get(u); out.append(f"== {u} -> {f} len={len(h)} {h[:150]!r}")
    t=re.search(r'<title>([^<]*)',h); out.append("  title: "+(t.group(1) if t else "-"))
    links=collections.Counter(re.findall(r'href="(/[^"#?]{1,60})',h))
    out.append("  links: "+", ".join(l for l,_ in links.most_common(40)))
    out.append("  m3u8: "+", ".join(sorted(set(re.findall(r'https?://[^"\'\s<>]+\.m3u8',h)))[:8]))
    out.append("  giatv ids: "+", ".join(sorted(set(re.findall(r'giatv-([\w-]+)',h)))[:40]))
open("busqueda_yt.txt","w").write("\n".join(out)+"\n")
