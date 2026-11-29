import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import sys
from playwright.sync_api import sync_playwright
A,B=sys.argv[1],sys.argv[2];T=int(sys.argv[3]) if len(sys.argv)>3 else 4
JS=r"""([A,B,T])=>{Object.assign(WEARX,{step:0.3,keep:0.75,min:0.2});Object.assign(LRN,{step:0.5,max:1});rnd=mulberry32(4100);const teamOf=mid=>RW_TEAMS.find(t=>t.m.includes(mid)).id;
 const M=newRankMatch({teams:[teamOf(A),teamOf(B)],map:'cityD',weather:'sunny',turns:12,lvl:1,seed:0});M.sim=1;
 M.units=M.units.filter(u=>u.mid===A||u.mid===B);const a=M.units.find(u=>u.mid===A),b=M.units.find(u=>u.mid===B);
 a.x=10;a.y=12;b.x=15;b.y=12;a.f=dirTo(1,0);a.f2=a.f;b.f=dirTo(-1,0);b.f2=b.f;startTurn(M);const L=[];const nm=u=>u.name.split(' ')[0];
 const orig=doAttack;doAttack=function(M,x,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const e of ev.slice(n))if(e.k==='atk')L.push(`  ${M.tick} ${nm(byId(M,e.a))}→${nm(byId(M,e.e))} ${e.n} ${e.r}${e.d?' '+e.d:''}${e.blind?' 死角':''}`);return r;};
 for(let t=0;t<T;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);L.push(`T${M.turn} ${nm(a)} ${a.x},${a.y} f${a.f}/${a.f2} path${JSON.stringify(a.path)} kite${JSON.stringify(a.kite)} hp${a.hp.toFixed(1)} ${a.main}/${a.sub} ${a.aiMode}| ${nm(b)} ${b.x},${b.y} hp${b.hp.toFixed(1)} ${b.main}/${b.sub} ${b.aiMode} wear${b.wear}`);
  while(M.tick<TICKS&&anyAction(M))stepTick(M);if(!a.alive||!b.alive)break;endTurn(M);M.over=false;}
 doAttack=orig;rnd=Math.random;L.push(`end ${nm(a)} ${a.alive} ${a.hp.toFixed(1)} / ${nm(b)} ${b.alive} ${b.hp.toFixed(1)}`);return L.join('\n');}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate(JS,[A,B,T]));b.close()
