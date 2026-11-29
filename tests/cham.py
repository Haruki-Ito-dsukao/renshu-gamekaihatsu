import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""([N,variants])=>{const ids=RW_TEAMS.map(t=>t.id).filter(t=>t!=='suwa'&&t!=='katori'),maps=Object.keys(RW_MAPS);const R={};
 for(const [name,v] of Object.entries(variants)){Object.assign(AIX,{chamD:2.5,chamStage:0},v.aix||{});
  const S={};const st=m=>S[m]=S[m]||{n:0,k:0,d:0,chamT:0,chamDie:0,chamKill:0};const tp={suwa:[0,0],katori:[0,0]};
  const orig=doAttack;
  doAttack=function(M,a,pl,ev,dmg,reg,link){const wasCham=isCham(a);const n=ev.length;const r=orig.apply(this,arguments);for(const x of ev.slice(n))if(x.k==='atk'&&x.d>0&&x.r!=='miss'){const e=byId(M,x.e);e._lh=x.a;e._lhc=wasCham||!!(pl&&pl.p&&pl.p.drop);}return r;};
  for(let g=0;g<N;g++){const r0=mulberry32(61000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
   const teams=['suwa','katori',sh[0],sh[1]];rnd=mulberry32(900+g);
   const ov={};
   const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:7000+g});M.sim=1;
   if(v.noCham)for(const u of M.units){for(const k of ['M','S']){const arr=u.slots?u.slots[k]:null;}
     if(hasT(u,'cham')){u.slots=u.slots||{};for(const sd of ['M','S']){const L=sd==='M'?u.slM:u.slS;}}}
   if(v.noCham)for(const u of M.units){for(const key of Object.keys(u))if(Array.isArray(u[key])&&u[key].includes('cham')&&u[key].length===4)u[key]=u[key].map(t=>t==='cham'?'':t);}
   for(const u of M.units)st(u.mid).n++;
   for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);const al=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));
     while(M.tick<TICKS&&anyAction(M)){const ch=new Set(M.units.filter(u=>u.alive&&isCham(u)).map(u=>u.uid));stepTick(M);for(const u of M.units)if(ch.has(u.uid)){st(u.mid).chamT++;if(!u.alive)st(u.mid).chamDie++;}}
     for(const u of M.units)if(al.has(u.uid)&&!u.alive){st(u.mid).d++;const k=u._lh&&byId(M,u._lh);if(k&&k.side!==u.side){st(k.mid).k++;if(u._lhc)st(k.mid).chamKill++;}}
     if(endTurn(M))break;}
   rwFinish(M);for(const sd of sidesOf(M)){const t=M.teams[sd];if(tp[t]){tp[t][0]+=M.pts[sd];const better=sidesOf(M).filter(o=>M.pts[o]>M.pts[sd]).length;if(!better)tp[t][1]++;}}}
  doAttack=orig;
  R[name]={teams:Object.fromEntries(Object.entries(tp).map(([t,[p,w]])=>[t,{pts:+(p/N).toFixed(2),top:Math.round(w/N*100)+'%'}])),
   chars:Object.fromEntries(['sasamori','miura','wakamura'].map(m=>{const s=S[m];return[MEM[m][0],{kpg:+(s.k/s.n).toFixed(2),dr:Math.round(s.d/s.n*100)+'%',chamTicks:+(s.chamT/s.n).toFixed(1),chamKill:s.chamKill,chamDie:s.chamDie}];}))};}
 rnd=Math.random;Object.assign(AIX,{chamD:2.5,chamStage:0});return R;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(pg.evaluate("Object.keys(makeUnit('sasamori','P','','x',false)).filter(k=>Array.isArray(makeUnit('sasamori','P','','x',false)[k])).join(',')"))
    r=pg.evaluate(JS,[300,{"now":{},"aggr":{"aix":{"chamD":1.5,"chamStage":1}},"none":{"noCham":1}}])
    for k,v in r.items():print(k,json.dumps(v,ensure_ascii=False))
    print('ERR',errs);b.close()
