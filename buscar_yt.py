import re, urllib.request, html as H
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0 Safari/537.36"}
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25); return r.geturl(), r.read(4000000).decode("utf-8","ignore")
    except Exception as e: return u, f"ERROR {e!r}"
def texto(h): return re.sub(r'\s+',' ',H.unescape(re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>',' | ',h,flags=re.S)))
out=[]
f,h=get("https://gia.tv/")
m=re.search(r'User Channels',h); out.append("ctx user channels: "+(h[max(0,m.start()-400):m.end()+50].replace("\n"," ") if m else "NO"))
for u in ["https://gia.tv/live.php","https://gia.tv/package-channels.php?id=45","https://gia.tv/package-channels.php?id=48","https://gia.tv/personalevent.php?id=211049"]:
    f,h=get(u)
    out.append(f"== {u} -> {f} len={len(h)}")
    t=texto(h); i=t.find("Sign In"); 
    out.append("  texto: "+re.sub(r'(\| )+','| ',t)[:3000])
    out.append("  hrefs: "+", ".join(sorted(set(re.findall(r'href="([^"#]{1,90})"',h)) - set())[:80]))
    out.append("  imgs alt: "+", ".join(sorted(set(re.findall(r'alt="([^"]{2,60})"',h)))[:80]))
    out.append("  m3u8: "+", ".join(sorted(set(re.findall(r'https?://[^"\'\s<>]+\.m3u8',h)))[:10]))
open("busqueda_yt.txt","w").write("\n".join(out)+"\n")
