import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const R={};const role=u=>{const ks=[...u.slots.M,...u.slots.S].filter(Boolean);if(ks.some(t=>['egret','ibis','lightning'].includes(t)))return'N';
   const bl=ks.some(t=>['kogetsu','scorpion','raygust'].includes(t)),rg=ks.some(t=>/^(asteroid|hound|viper|meteora|ar_|hg_|sg_|gl_)/.test(t));return bl&&!rg?'A':rg&&!bl?'S':'R';};
 const sn={shots:0,hits:0,dist:[],outVis:0,kills:0};
 for(let rep=0;rep<2;rep++)for(let a=1;a<=11;a++)for(let b=1;b<=11;b++){if(a===b)continue;const M=W.newMatch(1+((a+b+rep)%3),a,b,{lvl:2});
  for(const u of M.units){u._r=role(u);const s=R[u._r]=R[u._r]||{n:0,k:0,d:0};s.n++;}
  for(let g=0;g<6;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   while(M.tick<15&&W.anyAction(M)){const ev=W.stepTick(M);const last={};
     for(const e of ev){if(e.k==='atk'&&!e.splash){last[e.e]=e.a;if(e.kind==='snipe'){sn.shots++;if(e.r!=='miss')sn.hits++;const a=M.units.find(u=>u.uid===e.a),v=M.units.find(u=>u.uid===e.e);const d=Math.hypot(a.x-v.x,a.y-v.y);sn.dist.push(d);if(d>4+Math.min(2,Math.floor(M.map.h[v.y*M.map.W+v.x]/2)))sn.outVis++;}}
      if(e.k==='bail'){const v=M.units.find(u=>u.uid===e.uid);R[v._r].d++;const k=last[e.uid];if(k){const a=M.units.find(u=>u.uid===k);R[a._r].k++;}}}}
   if(W.endTurn(M))break;}}
 const out={};for(const k in R)out[k]={kills:(R[k].k/R[k].n).toFixed(2),deaths:(R[k].d/R[k].n).toFixed(2)};
 const avg=sn.dist.reduce((x,y)=>x+y,0)/sn.dist.length;
 return {roles:out,snipe:{shots:sn.shots,hitRate:(sn.hits/sn.shots).toFixed(2),avgDist:avg.toFixed(1),fromOutsideVision:(sn.outVis/sn.shots).toFixed(2)}};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate(JS));b.close()
