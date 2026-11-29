import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""()=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const g=23;const log=[];
 const r0=mulberry32(88000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
 rnd=mulberry32(3+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:15,lvl:1,seed:4+g});M.sim=1;
 for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
  const K=M.units.find(u=>u.name.startsWith('影浦'));
  if(M.turn===8){const e=byId(M,K.chase);log.push({start:[K.x,K.y],f:K.f,main:K.main,sub:K.sub,chase:e&&e.name,ex:e&&[e.x,e.y],cur:K.cur,mode:K.aiMode,path:K.path});
    while(M.tick<TICKS&&anyAction(M)){const vv=visAll(M);const ba=bestAttack(M,K,vv[K.side]);const pp=pointPlan(M,K);const cs=K.chase?chaseStep(M,K,vv[K.side]):null;
      const ev=stepTick(M);const mine=ev.filter(x=>x.uid===K.uid||x.a===K.uid||x.by===K.uid).map(x=>x.k+(x.txt?':'+x.txt:''));
      log.push({tick:M.tick,ba:ba?(byId(M,ba.e).name+':'+ba.p.t+':'+ba.cost):null,pp:!!pp,cs,pos:[K.x,K.y],cur:K.cur,e:e?[e.x,e.y,e.alive]:null,ev:mine.slice(0,4),evAll:ev.filter(x=>x.k!=='mv'&&x.k!=='turn').slice(0,3).map(x=>x.k+':'+(x.txt||'')+(x.uid?byId(M,x.uid).name:''))});}
    return log;}
  while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}
 return log;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for e in pg.evaluate(JS):print(json.dumps(e,ensure_ascii=False))
    print('ERR',errs[:3]);b.close()
