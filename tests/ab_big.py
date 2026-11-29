import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import sys,json
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]) if len(sys.argv)>1 else 60
SC=float(sys.argv[3]) if len(sys.argv)>3 else 0
TURNS=int(sys.argv[4]) if len(sys.argv)>4 else 10
VARS=json.loads(sys.argv[2]) if len(sys.argv)>2 else {"base":{"join":False,"coh":False},"J":{"join":True,"coh":False},"JC":{"join":True,"coh":True}}
JS=r"""([N,VARS,SC])=>{
 if(SC&&!window.__origRwMap){window.__origRwMap=rwMap;}
 if(SC){rwMap=key=>{const m=window.__origRwMap(key),W2=Math.round(m.W*SC),H2=Math.round(m.H*SC),h=[],t=[];for(let y=0;y<H2;y++)for(let x=0;x<W2;x++){const sx=Math.min(m.W-1,Math.floor(x/SC)),sy=Math.min(m.H-1,Math.floor(y/SC));h.push(m.h[sy*m.W+sx]);t.push(m.t[sy*m.W+sx]);}return{W:W2,H:H2,dz:0,h,t};};}
 const ids=RW_TEAMS.map(t=>t.id),maps=Object.keys(RW_MAPS),out={};
 for(const [name,cfg] of Object.entries(VARS)){
  let tot=0,pts=0,rank=0,surv=0,win=0,lost=0,soloD=0,dn=0,iso=0,isoN=0;const t0=performance.now();
  for(let g=0;g<N;g++){
   const r0=mulberry32(9000+g);const sh=ids.slice().sort(()=>r0()-.5);const teams=sh.slice(0,4);
   const map=maps[Math.floor(r0()*maps.length)];
   const {rwx,...ax}=cfg;Object.assign(RWX,{cover:1,coverR:2.5,coverB:4,coverK:1,warn:1,focus:1,focusB:15},rwx||{});Object.assign(AIX,{join:false,coh:false,esc:0,joinSd:{P:true}},ax);
   rnd=mulberry32(777+g);
   const M=newRankMatch({teams,map,weather:'sunny',turns:10,lvl:1,seed:1234+g});M.sim=1;
   for(let t=0;t<30;t++){for(const sd of sidesOf(M))aiPlan(M,sd,M.lvl);
     if(M.turn<=3){const us=M.units.filter(u=>u.alive&&u.side==='P'&&roleOf(u)!=='N');for(const u of us){const o=us.filter(a=>a!==u);if(!o.length)continue;isoN++;if(Math.min(...o.map(a=>Math.hypot(a.x-u.x,a.y-u.y)))>4)iso++;}}
     const before=M.units.filter(u=>u.alive&&u.side==='P');
     while(M.tick<TICKS&&anyAction(M))stepTick(M);
     for(const u of before)if(!u.alive)lost++;
     if(endTurn(M))break;}
   const sc=sidesOf(M).map(sd=>[sd,M.pts[sd]||0,M.units.filter(u=>u.alive&&u.side===sd).length]);
   const mine=sc.find(x=>x[0]==='P');const better=sc.filter(x=>x[1]>mine[1]).length;
   pts+=mine[1];tot+=sc.reduce((t,x)=>t+x[1],0);rank+=better+1;surv+=mine[2];if(better===0)win++;}
  rnd=Math.random;
  out[name]={tot:+(tot/N).toFixed(2),pts:+(pts/N).toFixed(2),rank:+(rank/N).toFixed(2),surv:+(surv/N).toFixed(2),top:Math.round(win/N*100)+'%',lost:+(lost/N).toFixed(2),iso13:Math.round(iso/Math.max(1,isoN)*100)+'%',sec:+((performance.now()-t0)/1000).toFixed(1)};}
 Object.assign(AIX,{join:false,coh:false,esc:0,joinSd:null});Object.assign(RWX,{cover:1,warn:1,focus:1});return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.set_default_timeout(0)
    print(json.dumps(pg.evaluate(JS.replace('turns:10','turns:'+str(TURNS)),[N,VARS,SC]),ensure_ascii=False));b.close()
