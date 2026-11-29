import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='kageura'),maps=Object.keys(RW_MAPS);
 const D={deaths:0,turnOfDeath:{},attackersInDeathTurn:{},faWhenHit:0,hitsTaken:0,shieldUp:0,killers:{},foesNearAtTurnStart:{},hpStart:0,stage:0,turns:0,join:0,go:0};
 const orig=doAttack;
 doAttack=function(M,a,pl,ev,dmg,reg,link){const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'){const E=byId(M,x.e);if(E.mid==='kageura'&&x.d>0){D.hitsTaken++;const both=TRIG[E.main]&&TRIG[E.sub]&&isAtk(E.main)&&isAtk(E.sub);if(both)D.faWhenHit++;E._atk=E._atk||new Set();E._atk.add(x.a);E._killer=byId(M,x.a).mid;}}return r;};
 for(let g=0;g<N;g++){const r0=mulberry32(22000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  const teams=['kageura',sh[0],sh[1],sh[2]];rnd=mulberry32(500+g);
  const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:300+g});M.sim=1;const K=M.units.find(u=>u.mid==='kageura');
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   if(K.alive){D.turns++;if(K.aiStage)D.stage++;if(K.aiJoin)D.join++;K._atk=new Set();const fn=M.units.filter(e=>e.alive&&e.side!==K.side&&dist(e,K)<=5).length;const kk=Math.min(fn,4);K._fn=kk;K._hp=K.hp/K.maxhp;}
   const was=K.alive;while(M.tick<TICKS&&anyAction(M))stepTick(M);
   if(was&&!K.alive){D.deaths++;D.turnOfDeath[M.turn]=(D.turnOfDeath[M.turn]||0)+1;const na=K._atk.size;D.attackersInDeathTurn[na]=(D.attackersInDeathTurn[na]||0)+1;D.killers[MEM[K._killer]?MEM[K._killer][0]:K._killer]=(D.killers[MEM[K._killer]?MEM[K._killer][0]:K._killer]||0)+1;D.foesNearAtTurnStart[K._fn]=(D.foesNearAtTurnStart[K._fn]||0)+1;D.hpStart+=K._hp;}
   if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;D.hpStart=+(D.hpStart/D.deaths).toFixed(2);D.faShare=Math.round(D.faWhenHit/D.hitsTaken*100)+'%';D.stageRate=Math.round(D.stage/D.turns*100)+'%';D.killers=Object.entries(D.killers).sort((a,b)=>b[1]-a[1]).slice(0,8);return D;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(json.dumps(pg.evaluate(JS,200),ensure_ascii=False));print('ERR',errs);b.close()
