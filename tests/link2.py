import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(lx)=>{Object.assign(LINKX,lx);
 const S={};let reg=[];const orig=doAttack;
 const holder=a=>has(a,'meleeLink')||has(a,'shootLink');
 doAttack=function(M,a,pl,ev,dmg,reg2,link){const clk=M.turn*TICKS+M.tick;const n0=ev.length;
   if(reg2)reg.push({clk,e:pl.e,uid:a.uid,side:a.side});
   const res=orig.apply(this,arguments);const r=ev.slice(n0).find(x=>x.k==='atk'&&x.a===a.uid);
   if(holder(a)){const k=(M.rw?'RW:':'EX:')+a.name;const s=S[k]=S[k]||{games:new Set(),atk:0,link:0,linkHit:0,linkDmg:0,dmg:0,cross:0};
     s.games.add(M.id||M);
     const d=r&&r.r!=='miss'&&r.dmg!=null?r.dmg:(r&&r.d)||0;
     if(link){s.link++;if(r&&r.r!=='miss')s.linkHit++;s.linkDmg+=d;
       const mates=reg.filter(x=>x.clk===clk&&x.e===pl.e&&x.uid!==a.uid);if(mates.length&&!mates.some(x=>x.side===a.side))s.cross++;}
     else{s.atk++;s.dmg+=d;}}
   return res;};
 // 試験：全カードを総当たり
 let ex=0;for(let a=0;a<TEAMS.length;a++)for(let b=0;b<TEAMS.length;b++){if(a===b)continue;for(const rule of [1,2,3]){const M=newMatch(rule,TEAMS[a].id,TEAMS[b].id,{lvl:1});M.id=Math.random();
   for(let g=0;g<20;g++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}ex++;}}
 /* const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);
 for(let g=0;g<200;g++){const r0=mulberry32(500+g);const sh=ids.slice().sort(()=>r0()-.5);
   const teams=['katori','kakizaki','oji'].includes(sh[0])?sh.slice(0,4):[ids[g%3===0?ids.indexOf('katori'):g%3===1?ids.indexOf('kakizaki'):ids.indexOf('oji')],...sh.filter(x=>!['katori','kakizaki','oji'].includes(x)).slice(0,3)];
   const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:10,lvl:1,seed:g});M.id=Math.random();M.sim=1;
   for(let t=0;t<30;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}}
 */ doAttack=orig;
 const out={};for(const[k,s]of Object.entries(S))out[k]={games:s.games.size,atkPerGame:+(s.atk/s.games.size).toFixed(1),linkPerGame:+(s.link/s.games.size).toFixed(2),linkRate:Math.round(s.link/Math.max(1,s.atk)*100)+'%',linkHit:Math.round(s.linkHit/Math.max(1,s.link)*100)+'%',dmgShare:Math.round(s.linkDmg/Math.max(1,s.linkDmg+s.dmg)*100)+'%',cross:s.cross};
 return {ex,out,sample:null};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    import sys
    r=pg.evaluate(JS,json.loads(sys.argv[1]));print(r['ex']);
    for k,v in sorted(r['out'].items()):print(k,json.dumps(v,ensure_ascii=False))
    b.close()
