import re, sys, urllib.request, html as H
sys.argv=["x"]; import check_m3u as C
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0 Safari/537.36"}
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25).read(4000000).decode("utf-8","ignore")
    except Exception as e: return f"ERROR {e!r}"
def norm(s): return re.sub(r'[^a-z0-9]','',H.unescape(s).lower())
out=[]; m3u=["#EXTM3U"]
# 1) Live TV: nombre -> watch.php?id
live=get("https://gia.tv/live.php")
pares=re.findall(r'href="(watch\.php\?id=\d+)".{0,1500}?alt="([^"]+)"',live,re.S)
mapa={}
for href,alt in pares: mapa.setdefault(norm(alt),href)
want_live={"TVS Cartoon Network":"Clásicos (inglés)","TVS Nostalgia Movies":"Clásicos (inglés)","TVS Western Movie Network":"Clásicos (inglés)","TVS Family Channel":"Clásicos (inglés)","TVS Hollywood History":"Clásicos (inglés)","TVS Tally Ho":"Clásicos (inglés)","Giniko Classic Cinema TV":"Clásicos (inglés)","Giniko Golden TV":"Clásicos (inglés)","Cartoon Classics":"Clásicos (inglés)","Classic TV":"Clásicos (inglés)","Fright Night Theater":"Clásicos (inglés)","Comedy Channel":"Clásicos (inglés)","Hot Rock TV":"Música","Country Backroads TV":"Música","Captiva TV":"Varios"}
for n,g in want_live.items():
    href=mapa.get(norm(n))
    if not href: out.append(f"LIVE {n}: sin link en live.php"); continue
    h=get("https://gia.tv/"+href)
    us=sorted(set(re.findall(r'https?://[^"\'\s<>\\]+\.m3u8[^"\'\s<>\\]*',h)))
    out.append(f"LIVE {n} ({href}): {us[:3] or ('login?' if 'Sign Up' in h else 'nada')}")
    if us: m3u+= [f'#EXTINF:-1 tvg-logo="" group-title="{g}",{n}', us[0]]
# 2) User channels (SSH101): nombre -> nmid
uc=get("https://gia.tv/package-channels.php?id=45")
pares=re.findall(r'href="watchssh101\.php\?nmid=([^"]+)".{0,1500}?alt="([^"]+)"',uc,re.S)
pares+=[(a,b) for b,a in re.findall(r'alt="([^"]+)".{0,800}?href="watchssh101\.php\?nmid=([^"]+)"',uc,re.S)]
um={}
for nmid,alt in pares: um.setdefault(norm(alt),nmid)
want_uc={"TALTALTVANIMACION":("TaltalTV Animación","Animación"),"TALTALTV ANIMACION2":("TaltalTV Animación 2","Animación"),"TALTALTV HD":("TaltalTV HD","Animación"),"GOGOPLAY SD":("Gogoplay SD","Animación"),"GOGOPLAY MAX":("Gogoplay MAX","Animación"),"GOGOPLAY TVE":("Gogoplay TVE","Animación"),"RETROX-MUSIC":("Retrox Music","Música"),"SuipachaTV":("Suipacha TV","Argentina"),"Cañuelas Noticias":("Cañuelas Noticias","Argentina"),"Berisso Radio Digital":("Berisso Radio Digital","Argentina"),"Cartoon Channel PH":("Cartoon Channel PH","Animación"),"Cine Heroes":("Cine Heroes","Animación"),"El Mago TV2":("El Mago TV2","Animación")}
for k,(n,g) in want_uc.items():
    nmid=um.get(norm(k))
    if not nmid:
        cand=[v for kk,v in um.items() if norm(k)[:8] in kk]
        out.append(f"UC {k}: sin match exacto, parecidos: {cand[:5]}"); 
        if not cand: continue
        nmid=cand[0]
    url=f"https://183.giatvcdn.com/ssh101/ssh101/{nmid}/playlist.m3u8"
    out.append(f"UC {k} -> {nmid}")
    m3u+= [f'#EXTINF:-1 tvg-logo="" group-title="{g}",{n}', url]
out.append(f"total pares live={len(mapa)} uc={len(um)}")
# 3) probar todo
for i in range(1,len(m3u),2):
    ok,det=C.probar(m3u[i+1]); out.append(f"PRUEBA {'OK ' if ok else ('?? ' if ok is None else 'MAL')} {m3u[i].rsplit(',',1)[1]} | {det} | {m3u[i+1]}")
open("tanda_gia.m3u","w").write("\n".join(m3u)+"\n")
open("busqueda_yt.txt","w").write("\n".join(out)+"\n")
