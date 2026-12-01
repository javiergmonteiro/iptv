import re, sys, urllib.request, html as H
from concurrent.futures import ThreadPoolExecutor
sys.argv=["x"]; import check_m3u as C
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0 Safari/537.36"}
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25).read(4000000).decode("utf-8","ignore")
    except Exception as e: return f"ERROR {e!r}"
def norm(s): return re.sub(r'[^a-z0-9]','',H.unescape(s).lower())
out=[]; m3u=["#EXTM3U"]
# Live TV: leer cada watch.php y sacar titulo + m3u8 de la misma pagina
live=get("https://gia.tv/live.php")
ids=sorted(set(re.findall(r'watch\.php\?id=(\d+)',live)),key=int)
def ficha(i):
    h=get(f"https://gia.tv/watch.php?id={i}")
    t=re.search(r'<title>\s*([^<]*?)\s*</title>',h)
    us=re.findall(r'https?://[^"\'\s<>\\]+\.m3u8[^"\'\s<>\\]*',h)
    return i,(H.unescape(t.group(1)) if t else "?"),(us[0] if us else None)
with ThreadPoolExecutor(8) as ex: fichas=list(ex.map(ficha,ids))
for i,t,u in fichas: out.append(f"FICHA {i} | {t} | {u}")
want_live={"TVS Cartoon Network":"Clásicos (inglés)","TVS Nostalgia Movies":"Clásicos (inglés)","TVS Western Movie Network":"Clásicos (inglés)","TVS Family Channel":"Clásicos (inglés)","TVS Hollywood History":"Clásicos (inglés)","TVS Tally Ho":"Clásicos (inglés)","Giniko Classic Cinema TV":"Clásicos (inglés)","Giniko Golden TV":"Clásicos (inglés)","Cartoon Classics":"Clásicos (inglés)","Classic TV":"Clásicos (inglés)","Fright Night Theater":"Clásicos (inglés)","Comedy Channel":"Clásicos (inglés)","Hot Rock TV":"Música","Country Backroads TV":"Música","Captiva TV":"Varios"}
for n,g in want_live.items():
    hit=[(i,t,u) for i,t,u in fichas if u and norm(n) in norm(t)]
    out.append(f"LIVE {n}: {hit[:2]}")
    if hit: m3u+=[f'#EXTINF:-1 tvg-logo="" group-title="{g}",{n}',hit[0][2]]
# User channels: la portada de SSH101 trae data-id y data-title juntos
s=get("https://ssh101.com/")
cards=re.findall(r'data-id="([^"]+)"\s+data-title="([^"]*)"\s+data-desc="([^"]*)"',s)
want_uc={"taltal":"Animación","gogoplay":"Animación","retrox":"Música","suipacha":"Argentina","cañuelas":"Argentina","canuelas":"Argentina","berisso":"Argentina","cartoonchannel":"Animación","cineheroes":"Animación","elmago":"Animación"}
vistos=set()
for cid,t,d in cards:
    nt=norm(t)+" "+norm(cid)
    for k,g in want_uc.items():
        if norm(k) in nt and cid not in vistos:
            vistos.add(cid); out.append(f"UC {cid} | {H.unescape(t)} | {H.unescape(d)[:80]}")
            m3u+=[f'#EXTINF:-1 tvg-logo="" group-title="{g}",{H.unescape(t).strip()}',f"https://183.giatvcdn.com/ssh101/ssh101/{cid}/playlist.m3u8"]
for i in range(1,len(m3u),2):
    ok,det=C.probar(m3u[i+1]); out.append(f"PRUEBA {'OK ' if ok else ('?? ' if ok is None else 'MAL')} {m3u[i].rsplit(',',1)[1]} | {det} | {m3u[i+1]}")
open("tanda_gia.m3u","w").write("\n".join(m3u)+"\n")
open("busqueda_yt.txt","w").write("\n".join(out)+"\n")
