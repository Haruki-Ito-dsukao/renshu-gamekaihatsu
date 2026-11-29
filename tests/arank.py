import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1])
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),A=RW_TEAMS.filter(t=>t.a).map(t=>t.id),B=ids.filter(t=>!A.includes(t)),maps=Object.keys(RW_MAPS);
 const R={};for(const t of ids)R[t]={n:0,rank:0,top:0,pts:0};const C={tp:0,leadKai:0,leadCarry:0,twin:0,spear:0,cham:0};const orig=doAttack;
 doAttack=function(M,a,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){if(String(x.n).startsWith('鉛弾（改）'))C.leadKai++;if(x.fa&&a.mid==='satori')C.twin++;if(x.t==='spear')C.spear++;}return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(55000+g);
  // A級1部隊＋B級3部隊、またはA級どうし
  const sa=A.slice();for(let i=sa.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sa[i],sa[j]]=[sa[j],sa[i]];}
  const sb=B.slice();for(let i=sb.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sb[i],sb[j]]=[sb[j],sb[i]];}
  const teams=g%3===2?sa.slice(0,4):[sa[0],sb[0],sb[1],sb[2]];
  rnd=mulberry32(700+g);const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:900+g,size:31});M.sim=1;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);for(const u of M.units)if(u.alive&&isAct(u,'cham'))C.cham++;
   while(M.tick<TICKS&&anyAction(M)){const ev=stepTick(M);for(const e of ev)if(e.k==='tp')C.tp++;}
   if(endTurn(M))break;for(const u of M.units)if(u.alive&&u.leadNow)C.leadCarry++;}
  rwFinish(M);for(const sd of sidesOf(M)){const tm=M.teams[sd];const better=sidesOf(M).filter(o=>M.pts[o]>M.pts[sd]).length;R[tm].n++;R[tm].rank+=better+1;if(!better)R[tm].top++;R[tm].pts+=M.pts[sd];}}
 doAttack=orig;rnd=Math.random;const out={};for(const t of ids){const r=R[t];if(r.n)out[t]=[r.n,+(r.rank/r.n).toFixed(2),Math.round(r.top/r.n*100)+'%',+(r.pts/r.n).toFixed(1)];}
 return {out,C};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,N);print(json.dumps(r['C'],ensure_ascii=False))
    for k,v in sorted(r['out'].items(),key=lambda x:x[1][1]):print(k,v)
    print('ERR',errs[:3]);b.close()
