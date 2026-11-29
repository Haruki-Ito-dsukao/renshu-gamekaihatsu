import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
JS=r"""([N,on,T])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='urushima'),maps=Object.keys(RW_MAPS);Object.assign(AIX,{style:on,styleSd:{P:true},lurkT:T});
 const R={k:0,d:0,surv:0,atk:0,hit:0,stealth:0,hideT:0,goT:0,turns:0,bag:0,firstAtkTurn:0,fa:0,deathTurn:0};const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){if(byId(M,x.a).mid==='urushima'){R.atk++;if(x.r!=='miss'&&x.d>0)R.hit++;if(x.stealth)R.stealth++;if(!M._fa){M._fa=M.turn;}}if(x.d>0&&x.r!=='miss')byId(M,x.e)._lh=x.a;}return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(91000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(6600+g);const M=newRankMatch({teams:['urushima',sh[0],sh[1],sh[2]],map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:8800+g});M.sim=1;const U=M.units.find(u=>u.mid==='urushima');
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);if(U.alive){R.turns++;if(isAct(U,'bag'))R.bag++;}
   const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units)if(al.has(u.uid)&&!u.alive){if(u===U){R.d++;R.deathTurn+=M.turn;}const k=u._lh&&byId(M,u._lh);if(k===U)R.k++;}
   if(endTurn(M))break;}
  rwFinish(M);if(U.alive)R.surv++;if(M._fa)R.firstAtkTurn+=M._fa;}
 doAttack=orig;rnd=Math.random;Object.assign(AIX,{style:1,styleSd:null,lurkT:4});
 return {kpg:+(R.k/N).toFixed(2),deathRate:Math.round(R.d/N*100)+'%',avgDeathTurn:+(R.deathTurn/Math.max(1,R.d)).toFixed(1),surv:Math.round(R.surv/N*100)+'%',atkPerGame:+(R.atk/N).toFixed(1),hitRate:Math.round(R.hit/Math.max(1,R.atk)*100)+'%',stealthKills:R.stealth,bagTurns:Math.round(R.bag/R.turns*100)+'%'};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for on,T in [(0,4),(1,4)]:print(on,T,json.dumps(pg.evaluate(JS,[300,on,T]),ensure_ascii=False))
    b.close()
