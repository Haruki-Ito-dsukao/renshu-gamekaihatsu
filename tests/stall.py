import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS=r"""(N)=>{const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS);let stallTurns=0,contactTurns=0,lastKillTurnSum=0,games=0;
 for(let g=0;g<N;g++){const r0=mulberry32(19000+g);const sh=ids.slice();for(let i=sh.length-1;i>0;i--){const j=Math.floor(r0()*(i+1));[sh[i],sh[j]]=[sh[j],sh[i]];}
  rnd=mulberry32(10+g);const M=newRankMatch({teams:sh.slice(0,4),map:maps[g%maps.length],weather:'sunny',turns:12,lvl:1,seed:20+g});M.sim=1;games++;let lastK=0;
  for(let t=0;t<40;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   const contact=M.units.some(a=>a.alive&&M.units.some(b=>b.alive&&b.side!==a.side&&dist(a,b)<=2.5));
   const hp0=M.units.reduce((s,u)=>s+(u.alive?u.hp:0),0),al0=M.units.filter(u=>u.alive).length;
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   const hp1=M.units.reduce((s,u)=>s+(u.alive?u.hp:0),0),al1=M.units.filter(u=>u.alive).length;
   if(contact){contactTurns++;if(hp1>=hp0-0.5&&al1===al0)stallTurns++;}
   if(al1<al0)lastK=M.turn;
   if(endTurn(M))break;}
  lastKillTurnSum+=lastK;}
 rnd=Math.random;return {contactTurns,stallRate:Math.round(stallTurns/contactTurns*100)+'%',avgLastKillTurn:+(lastKillTurnSum/games).toFixed(1)};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.set_default_timeout(0)
    print(pg.evaluate(JS,200));b.close()
