import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(cfgs)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS),R={};
for(const [name,cfg] of Object.entries(cfgs)){const st={joinTurns:0,unitTurns:0,deathJoin:0,deathNon:0,deathByTurn:Array(11).fill(0),killsByTurn:Array(11).fill(0),hpLostJoin:0,hpLostNon:0};
 for(let g=0;g<150;g++){const r0=mulberry32(9000+g);const teams=ids.slice().sort(()=>r0()-.5).slice(0,4);const map=maps[Math.floor(r0()*maps.length)];
  Object.assign(AIX,{join:false,coh:false,esc:0,joinSd:{P:true}},cfg);rnd=mulberry32(777+g);
  const M=newRankMatch({teams,map,weather:'sunny',turns:10,lvl:1,seed:1234+g});M.sim=1;
  for(let t=0;t<30;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   const P=M.units.filter(u=>u.alive&&u.side==='P'&&roleOf(u)!=='N');const hp0=new Map(P.map(u=>[u.uid,u.hp]));const p0=M.pts.P||0;
   for(const u of P){st.unitTurns++;if(u.aiJoin)st.joinTurns++;}
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of P){const l=hp0.get(u.uid)-(u.alive?u.hp:0);if(u.aiJoin)st.hpLostJoin+=l;else st.hpLostNon+=l;if(!u.alive){if(u.aiJoin)st.deathJoin++;else st.deathNon++;st.deathByTurn[M.turn]++;}}
   st.killsByTurn[M.turn]+=(M.pts.P||0)-p0;
   if(endTurn(M))break;}}
 rnd=Math.random;R[name]=st;}
Object.assign(AIX,{join:true,coh:true,joinSd:null});return R;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,{"base":{},"b1":{"join":True,"joinQ":10,"joinOpp":0.8,"joinBud":0,"joinBag":1}})
    for k,v in r.items():print(k,json.dumps(v))
    b.close()
