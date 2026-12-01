import re, urllib.request
h=urllib.request.urlopen(urllib.request.Request("https://ssh101.com/",headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130.0 Safari/537.36"}),timeout=30).read(4000000).decode("utf-8","ignore")
out=[]
ids=re.findall(r'data-id="([^"]+)"\s+data-title="([^"]*)"\s+data-desc="([^"]*)"\s+data-bitrate="([^"]*)"',h)
out.append(f"canales en Live now: {len(ids)}")
mine=["myevent2025","magicplus","retrotoons","retyroxtv","simplat","mixboliviatvhd","cartoonclasico","dball","gokupelis","gogoplay","monitvhd","retromagicochnl"]
for i in ids:
    if i[0] in mine or re.search(r'locomot|magic|retro|cartoon|anime|toon|dragon|simpson',i[1]+i[2],re.I): out.append(" | ".join(i))
open("busqueda_yt.txt","w").write("\n".join(out)+"\n")
