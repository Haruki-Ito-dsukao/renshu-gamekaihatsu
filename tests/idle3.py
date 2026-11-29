import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);const R={ut:0,idle:0,trulyIdle:0,tiMode:{},tiKnown:{},byKnown:{},byMode:{},streak3:0,ex:[]};const inc=(o,k)=>o[k]=(o[k]||0)+1;
 const orig=doAttack;let atkd=new Set();doAttack=function(M,a){atkd.add(a.uid);return orig.apply(this,arguments);};
 for(let g=0;g<N;g++){const r0=mulberry32(88000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(3+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:15,lvl:1,seed:4+g});M.sim=1;const st={};
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   const info=new Map();for(const u of M.units){if(!u.alive||roleOf(u)==='N')continue;const v=sideVision(M,u.side);const kn=knownFoes(M,u.side,v).filter(k=>!k.fake);
     info.set(u.uid,{x:u.x,y:u.y,vis:kn.filter(k=>k.vis).length,rad:kn.filter(k=>!k.vis&&!k.old).length,old:kn.filter(k=>k.old).length,mode:u.aiMode||'-',path:u.path.length,act:u.main+'/'+u.sub,cur:u.cur});}
   atkd=new Set();while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units){const i=info.get(u.uid);if(!i||!u.alive)continue;R.ut++;const moved=u.x!==i.x||u.y!==i.y;
     if(!moved&&!atkd.has(u.uid)&&u.cur>=3){R.trulyIdle++;inc(R.tiMode,i.mode+'|'+i.act);inc(R.tiKnown,i.vis?'見えている':i.rad?'レーダーのみ':i.old?'記憶のみ':'何も分からない');if(R.ex.length<12&&i.mode==='chase')R.ex.push({name:u.name,turn:M.turn,...i,chase:u.chase&&byId(M,u.chase)?byId(M,u.chase).name+'@'+dist(u,byId(M,u.chase)).toFixed(1)+(sideVision(M,u.side).vis.has(u.chase)?'見':'レ')+' h'+hU(M,u)+'→'+hU(M,byId(M,u.chase))+' fan'+(profiles(u).some(p=>!p.esc&&inFanXY(u,byId(M,u.chase).x,byId(M,u.chase).y,p.arc))?1:0):null,prof:profiles(u).filter(p=>!p.esc).map(p=>p.n+':'+p.r).join(',')});}
     if(!moved){R.idle++;const k=i.vis?'見えている':i.rad?'レーダーのみ':i.old?'記憶のみ':'何も分からない';inc(R.byKnown,k);inc(R.byMode,i.mode+(i.path?'(path有)':'(path無)'));
       st[u.uid]=(st[u.uid]||0)+1;if(st[u.uid]===3){R.streak3++;}}else st[u.uid]=0;}
   if(endTurn(M))break;}}
 doAttack=orig;rnd=Math.random;R.tiMode=Object.fromEntries(Object.entries(R.tiMode).sort((a,b)=>b[1]-a[1]).slice(0,12));R.idleRate=Math.round(R.idle/R.ut*100)+'%';return R;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,150)
    print({k:v for k,v in r.items() if k!='ex'})
    for e in r['ex']:print(json.dumps(e,ensure_ascii=False))
    print('ERR',errs[:3]);b.close()
