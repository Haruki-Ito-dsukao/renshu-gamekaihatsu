import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(cfgs)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS),R={};
for(const [name,cfg] of Object.entries(cfgs)){Object.assign(AIX,{join:false,coh:false,esc:0,joinSd:null},cfg);
 const st={ut:0,jn:0,why:{vis:0,far:0,near:0,amb:0},d:{}};
 for(let g=0;g<150;g++){const r0=mulberry32(9000+g);const teams=ids.slice().sort(()=>r0()-.5).slice(0,4);rnd=mulberry32(777+g);
  const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:10,lvl:1,seed:1234+g});M.sim=1;
  for(let t=0;t<30;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   for(const sd of sidesOf(M)){const v=sideVision(M,sd);const us=M.units.filter(u=>u.alive&&u.side===sd&&roleOf(u)!=='N');
     const visE=M.units.some(e=>e.alive&&e.side!==sd&&v.vis.has(e.uid));
     for(const u of us){const o=us.filter(a=>a!==u);if(!o.length)continue;st.ut++;if(u.aiJoin)st.jn++;
       const md=Math.min(...o.map(a=>Math.hypot(a.x-u.x,a.y-u.y)));(st.d[M.turn]=st.d[M.turn]||[]).push(md);
       if(md>4){if(visE)st.why.vis++;else if(md>9)st.why.far++;}else st.why.near++;}}
   while(M.tick<TICKS&&anyAction(M))stepTick(M);if(endTurn(M))break;}}
 rnd=Math.random;const dd={};for(const t of [1,2,3,4,5,7])if(st.d[t])dd['T'+t]=(st.d[t].reduce((a,b)=>a+b,0)/st.d[t].length).toFixed(1)+' / '+Math.round(st.d[t].filter(x=>x<=4).length/st.d[t].length*100)+'%';
 R[name]={joinRate:(st.jn/st.ut*100).toFixed(1)+'%',isolated_blockedByVisibleEnemy:Math.round(st.why.vis/st.ut*100)+'%',isolated_noVisFar:Math.round(st.why.far/st.ut*100)+'%',grouped:Math.round(st.why.near/st.ut*100)+'%',dist_by_turn:dd};}
Object.assign(AIX,{join:false,coh:false,esc:0,joinSd:null});return R;}"""
B={"joinOpp":0.8,"joinBud":0,"joinBag":1,"join":True,"joinV":1,"joinAmb":1,"joinMid":1,"joinProg":0.3,"supW":0,"outJoin":0,"joinQ":0,"joinMax":9}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    B2=dict(B,joinV=0,joinQ=7);B3=dict(B,joinV=0,joinQ=7,joinMax=99);r=pg.evaluate(JS,{"Q7all":B2,"Q7Mall":B3})
    for k,v in r.items():print(k,json.dumps(v,ensure_ascii=False))
    b.close()
