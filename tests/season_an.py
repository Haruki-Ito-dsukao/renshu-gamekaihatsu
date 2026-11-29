import json,sys,collections
for f in sys.argv[1:]:
    d=json.load(open(f));nm=d['names'];res=d['res'];N=len(res)
    rk=collections.defaultdict(list);pt=collections.defaultdict(list)
    for s in res:
        for i,(t,p) in enumerate(s):rk[t].append(i+1);pt[t].append(p)
    canon={'ninomiya':1,'tamakoma2':2,'kageura':3,'ikoma':4,'oji':5,'azuma':6}
    print(f,'seasons',N)
    for t in sorted(rk,key=lambda t:sum(rk[t])/N):
        r=rk[t];print(f"{nm[t]:<6} 平均{sum(r)/N:5.2f}位  1位{sum(x==1 for x in r)*100//N:3d}%  2位以内{sum(x<=2 for x in r)*100//N:3d}%  平均{sum(pt[t])/N:4.1f}点  原作{canon.get(t,'-')}")
