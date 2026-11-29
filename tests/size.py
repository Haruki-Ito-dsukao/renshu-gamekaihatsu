import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json,sys
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]);CF=json.loads(sys.argv[2])
JS=r"""([N,size,turns])=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const R={kills:0,firstKill:0,fkN:0,contact:0,cN:0,surv:0,aliveEnd:0,idle:0,ut:0,ms:0,turnsPlayed:0};const orig=doAttack;let M=null;let firstAtk=0;
 doAttack=function(M2,a){if(!firstAtk)firstAtk=M2.turn;return orig.apply(this,arguments);};
 for(let g=0;g<N;g++){const r0=mulberry32(55000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(700+g);const t0=performance.now();M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns,lvl:1,seed:900+g,size});M.sim=1;firstAtk=0;let fk=0;
  for(let t=0;t<60;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const pos=new Map();for(const u of M.units)if(u.alive){pos.set(u.uid,[u.x,u.y,u.cur]);R.ut++;}
   const al=M.units.filter(u=>u.alive).length;while(M.tick<TICKS&&anyAction(M))stepTick(M);
   if(!fk&&M.units.filter(u=>u.alive).length<al)fk=M.turn;
   if(endTurn(M))break;}
  R.ms+=performance.now()-t0;rwFinish(M);R.turnsPlayed+=M.turn;
  const dead=M.units.filter(u=>!u.alive).length;R.kills+=dead;if(fk){R.firstKill+=fk;R.fkN++;}if(firstAtk){R.contact+=firstAtk;R.cN++;}if(M.surv)R.surv++;R.aliveEnd+=M.units.filter(u=>u.alive).length;}
 doAttack=orig;rnd=Math.random;
 return {size,turns,ベイルアウト数:+(R.kills/N).toFixed(1),初交戦ターン:+(R.contact/R.cN).toFixed(1),初撃破ターン:+(R.firstKill/R.fkN).toFixed(1),生存点決着:Math.round(R.surv/N*100)+'%',終了時生存:+(R.aliveEnd/N).toFixed(1),ms:Math.round(R.ms/N)};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    for s,t in CF:print(json.dumps(pg.evaluate(JS,[N,s,t]),ensure_ascii=False),flush=True)
    print('ERR',errs[:3]);b.close()
