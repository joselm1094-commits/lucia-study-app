import json,sys,collections
d=sys.argv[1]
for r in ("1320","1300","1290"):
    data=json.load(open(f"{d}/r{r}.json"))["data"]
    cnt=collections.Counter(); mx=collections.defaultdict(int)
    for x in data:
        if x["ambito"]["codigo"]!="1": continue
        y=x["fecha_disposicion"][:4]
        if int(y)<2011: continue
        cnt[y]+=1
        try:
            n,yy=x["numero_oficial"].split("/"); mx[yy]=max(mx[yy],int(n))
        except Exception: pass
    print(r, len(data), "min fecha", min(x["fecha_disposicion"] for x in data))
    for y in sorted(cnt): print(" ",y,"registros",cnt[y],"max_num",mx.get(y))
