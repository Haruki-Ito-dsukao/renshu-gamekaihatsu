import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS=r"""()=>{
 const teams=[['tamakoma2','ninomiya','kageura','ikoma'],['kakizaki','katori','suwa','nasu'],['oji','azuma','yuba','arafune']];
 const maps=['cityA','cityB','river','factory'];
 const byT={},iso={},first={},kills={solo:0,grp:0};let games=0;
 for(let g=0;g<24;g++){const M=newRankMatch({teams:teams[g%3],map:maps[g%4],weather:'sunny',turns:10,lvl:1});M.sim=1;games++;
  for(let t=0;t<10;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
   // ターン開始時点の「スナイパー以外」の味方との距離
   for(const sd of sidesOf(M)){const us=M.units.filter(u=>u.alive&&u.side===sd&&roleOf(u)!=='N');
     for(const u of us){const others=M.units.filter(a=>a.alive&&a.side===sd&&a!==u&&roleOf(a)!=='N');if(!others.length)continue;
       const d=Math.min(...others.map(a=>Math.hypot(a.x-u.x,a.y-u.y)));(byT[t]=byT[t]||[]).push(d);}}
   const before=new Set(M.units.filter(u=>u.alive).map(u=>u.uid));
   while(M.tick<TICKS&&anyAction(M))stepTick(M);
   for(const u of M.units)if(before.has(u.uid)&&!u.alive&&roleOf(u)!=='N'){const ally=M.units.filter(a=>a.alive&&a.side===u.side&&a!==u&&roleOf(a)!=='N');
     const d=ally.length?Math.min(...ally.map(a=>Math.hypot(a.x-u.x,a.y-u.y))):99;if(d>5)kills.solo++;else kills.grp++;}
   if(endTurn(M))break;}}
 const out={};for(const t in byT){const a=byT[t];out[+t+1]={avg:+(a.reduce((x,y)=>x+y,0)/a.length).toFixed(1),within4:Math.round(a.filter(d=>d<=4).length/a.length*100)+'%'};}
 return {games,out,kills};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate(JS));b.close()
