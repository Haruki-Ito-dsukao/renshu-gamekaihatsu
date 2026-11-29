import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='ikoma'),maps=Object.keys(RW_MAPS);const B={};let kills=0,wallOpp=0,ikTurns=0,inRangeTurns=0;const orig=doAttack;
 doAttack=function(M,a,pl,ev){const n=ev.length;const r=orig.apply(this,arguments);for(const e of ev.slice(n))if(e.k==='atk'&&a.mid==='ikoma'){const d=dist(a,byId(M,e.e));const band=d<=1.5?'〜1.5':d<=3.2?'1.5〜3.2':'3.2〜4.7';const k=e.n+'|'+band;const s=B[k]||(B[k]={n:0,hit:0,dmg:0});s.n++;if(e.r==='hit'||e.r==='break'){s.hit++;s.dmg+=e.d||0;}byId(M,e.e)._lhI=1;}return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(91000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(6600+g);const M=newRankMatch({teams:['ikoma',sh[0],sh[1],sh[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:8800+g,size:31});M.sim=1;const I=M.units.find(u=>u.mid==='ikoma');
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   if(I.alive){ikTurns++;const v=sideVision(M,I.side);let wo=false,ir=false;for(const e of M.units){if(!e.alive||e.side===I.side)continue;const d=dist(I,e);if(d>4.7||d<=1.5)continue;if(!(v.vis.has(e.uid)||v.radar.has(e.uid)))continue;if(los(M.map,I.x,I.y,e.x,e.y))ir=true;else wo=true;}if(wo)wallOpp++;if(ir)inRangeTurns++;}
   while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;return {B,ikTurns,wallOpp,inRangeTurns};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,150)
    print('生駒が生きているターン',r['ikTurns'],' 射程内で射線が通る敵がいるターン',r['inRangeTurns'],' 射程内だが壁越し（射線なし）の敵だけいるor含むターン',r['wallOpp'])
    for k,v in sorted(r['B'].items()):print(k,v)
    print('ERR',errs[:2]);b.close()
