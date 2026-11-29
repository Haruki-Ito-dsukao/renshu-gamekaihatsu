import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
A=sys.argv[1];B=sys.argv[2];PATCH=sys.argv[3] if len(sys.argv)>3 else ''
JS=r"""([A,B,N])=>{const teamOf=mid=>RW_TEAMS.find(t=>t.m.includes(mid)).id;const S={};const modes={};let wa=0,wb=0;
 const orig=doAttack;doAttack=function(M,x,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const e of ev.slice(n))if(e.k==='atk'){const k=byId(M,e.a).mid+':'+e.n+(e.fa?'(FA)':'')+':'+e.r;S[k]=(S[k]||0)+1;}return r;};
 for(let g=0;g<N;g++){rnd=mulberry32(700+g);
  const M=newRankMatch({teams:[teamOf(A),teamOf(B)],map:'cityD',weather:'sunny',turns:12,lvl:1,seed:g});M.sim=1;
  M.units=M.units.filter(u=>u.mid===A||u.mid===B);const a=M.units.find(u=>u.mid===A),b=M.units.find(u=>u.mid===B);
  a.x=9;a.y=12;b.x=15;b.y=12;a.f=dirTo(1,0);a.f2=a.f;b.f=dirTo(-1,0);b.f2=b.f;startTurn(M);
  for(let t=0;t<8;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const k=a.aiMode+'|'+a.main+'/'+a.sub+(a.kite?'|kite':'');modes[k]=(modes[k]||0)+1;while(M.tick<TICKS&&anyAction(M))stepTick(M);if(!a.alive||!b.alive)break;endTurn(M);M.over=false;}
  if(a.alive&&!b.alive)wa++;else if(b.alive&&!a.alive)wb++;}
 doAttack=orig;rnd=Math.random;return {wa,wb,S:Object.entries(S).sort((x,y)=>y[1]-x[1]).slice(0,16),modes:Object.entries(modes).sort((x,y)=>y[1]-x[1]).slice(0,8)};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    if PATCH:pg.evaluate(PATCH)
    r=pg.evaluate(JS,[A,B,60]);print('win',r['wa'],r['wb']);print('modes',r['modes'])
    for k,v in r['S']:print(' ',k,v)
    print('ERR',errs[:2]);b.close()
