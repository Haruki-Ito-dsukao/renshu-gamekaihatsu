import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(cfg)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);Object.assign(AIX,{join:false,coh:false,esc:0,joinSd:null},cfg);
 const st={iso:0,localVis:0,radarOnly:0,noneKnown:0,joined:0,lastT:0};
 for(let g=0;g<100;g++){const r0=mulberry32(9000+g);const teams=ids.slice().sort(()=>r0()-.5).slice(0,4);rnd=mulberry32(777+g);
  const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:10,lvl:1,seed:1234+g});M.sim=1;
  for(let t=0;t<30;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   for(const sd of sidesOf(M)){const v=sideVision(M,sd);const us=M.units.filter(u=>u.alive&&u.side===sd&&roleOf(u)!=='N');
     for(const u of us){const o=us.filter(a=>a!==u);if(!o.length)continue;const md=Math.min(...o.map(a=>Math.hypot(a.x-u.x,a.y-u.y)));if(md<=4)continue;st.iso++;
       if(M.turn>=maxT(M)-1){st.lastT++;continue;}
       const vis=M.units.filter(e=>e.alive&&e.side!==sd&&v.vis.has(e.uid)),rad=M.units.filter(e=>e.alive&&e.side!==sd&&v.radar.has(e.uid));
       if(vis.some(e=>Math.hypot(e.x-u.x,e.y-u.y)<=7))st.localVis++;else if(u.aiJoin)st.joined++;else if(!vis.length&&!rad.length)st.noneKnown++;else st.radarOnly++;}}
   while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}}
 rnd=Math.random;Object.assign(AIX,{join:false,coh:false,esc:0,joinSd:null});return st;}"""
B={"joinOpp":0.8,"joinBud":0,"joinBag":1,"join":True,"joinV":0,"joinAmb":1,"joinMid":1,"joinProg":0.3,"supW":0,"outJoin":0,"joinQ":7,"joinMax":99,"ambStrict":1}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(pg.evaluate(JS,B));b.close()
