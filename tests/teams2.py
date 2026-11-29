import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]);F=sys.argv[2]
JS=r"""([N,SZ])=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const R={};for(const t of ids)R[t]={n:0,rank:0,top:0,pts:0};let bails={},alive={};
 for(let g=0;g<N;g++){const r0=mulberry32(55000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(700+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:900+g,size:SZ});M.sim=1;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}
  rwFinish(M);for(const sd of sidesOf(M)){const tm=M.teams[sd];const better=sidesOf(M).filter(o=>M.pts[o]>M.pts[sd]).length;R[tm].n++;R[tm].rank+=better+1;if(!better)R[tm].top++;R[tm].pts+=M.pts[sd];}
  for(const u of M.units){if(!['ninomiya','azuma','kageura','murakami','kuga','ikoma','hyuse'].includes(u.mid))continue;alive[u.mid]=(alive[u.mid]||0)+1;if(!u.alive)bails[u.mid]=(bails[u.mid]||0)+1;}}
 rnd=Math.random;const out={};for(const t of ids){const r=R[t];if(r.n)out[t]=[+(r.rank/r.n).toFixed(2),Math.round(r.top/r.n*100)+'%',+(r.pts/r.n).toFixed(1)];}
 const surv={};for(const k in alive)surv[k]=Math.round((1-(bails[k]||0)/alive[k])*100)+'%';return {out,surv};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto('file://'+F);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,[N,int(sys.argv[3])]);print(F.split('/')[-1],sys.argv[3]);print(json.dumps(r['out'],ensure_ascii=False));print('生存率',json.dumps(r['surv'],ensure_ascii=False));b.close()
