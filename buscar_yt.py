import re, urllib.request, collections, html as H
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0 Safari/537.36"}
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25); return r.geturl(), r.read(3000000).decode("utf-8","ignore")
    except Exception as e: return u, f"ERROR {e!r}"
out=[]
f,h=get("https://gia.tv/")
txt=re.sub(r'\s+',' ',H.unescape(re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>',' ',h,flags=re.S)))
out.append("HOME texto: "+txt[:1500])
out.append("HOME hrefs: "+", ".join(sorted(set(re.findall(r'href="([^"#]{1,90})"',h)))[:60]))
for u in ["https://gia.tv/package-channels.php","https://gia.tv/vod2.php"]:
    f,h=get(u)
    txt=re.sub(r'\s+',' ',H.unescape(re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>',' ',h,flags=re.S)))
    out.append(f"== {u} -> {f} len={len(h)}")
    out.append("  texto: "+txt[:2500])
    out.append("  hrefs: "+", ".join(sorted(set(re.findall(r'href="([^"#]{1,90})"',h)))[:60]))
    out.append("  m3u8: "+", ".join(sorted(set(re.findall(r'https?://[^"\'\s<>]+\.m3u8',h)))[:10]))
open("busqueda_yt.txt","w").write("\n".join(out)+"\n")
