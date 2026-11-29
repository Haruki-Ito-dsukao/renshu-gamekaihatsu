import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""(cfgs)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS),R={};
for(const [name,rwx] of Object.entries(cfgs)){Object.assign(RWX,rwx);const st={g:[0,0],i:[0,0],kills2v1:0,kills1v1:0};
 for(let g=0;g<200;g++){const r0=mulberry32(9000+g);const teams=ids.slice().sort(()=>r0()-.5).slice(0,4);rnd=mulberry32(777+g);
  const M=newRankMatch({teams,map:maps[g%maps.length],weather:'sunny',turns:10,lvl:1,seed:1234+g});M.sim=1;
  for(let t=0;t<30;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   const live=M.units.filter(u=>u.alive&&roleOf(u)!=='N');const grp=new Map(live.map(u=>[u.uid,M.units.some(o=>o.alive&&o!==u&&o.side===u.side&&dist(o,u)<=2.5)]));
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of live){const k=grp.get(u.uid)?'g':'i';st[k][0]++;if(!u.alive)st[k][1]++;}
   if(endTurn(M))break;}}
 rnd=Math.random;R[name]={grouped_unitTurns:st.g[0],grouped_deathRate:(st.g[1]/st.g[0]*100).toFixed(1)+'%',isolated_unitTurns:st.i[0],isolated_deathRate:(st.i[1]/st.i[0]*100).toFixed(1)+'%'};}
Object.assign(RWX,{cover:1,warn:1,focus:1});return R;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    r=pg.evaluate(JS,{"off":{"cover":0,"warn":0,"focus":0},"S":{"cover":1,"warn":1,"focus":1,"coverB":4,"coverK":1,"focusB":15,"coverR":2.5}})
    for k,v in r.items():print(k,json.dumps(v))
    b.close()
