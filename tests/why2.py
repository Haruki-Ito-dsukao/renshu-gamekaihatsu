import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""(n)=>{const W=__wt;const st={d:0,outnum:0,knownAtPlan0:0,struck:0,hpFullHit:0,dmgTaken:[],atkersOnIt:[],hitsBeforeDeath:[]};
 for(let i=0;i<n;i++){const a=1+(i%11),b0=1+((i*7+3)%11),b=b0===a?((a%11)+1):b0;
  const M=W.newMatch(1+(i%3),a,b,{lvl:2});
  for(const u of M.units){const ks=[...u.slots.M,...u.slots.S].filter(Boolean);u._A=ks.some(t=>['kogetsu','scorpion','raygust'].includes(t))&&!ks.some(t=>/^(asteroid|hound|viper|meteora|egret|ibis|lightning|ar_|hg_|sg_|gl_)/.test(t));}
  for(let g=0;g<6;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   const kn={};for(const u of M.units)if(u._A&&u.alive){u._hits=0;u._atk=new Set();u._struck=0;}
   while(M.tick<15&&W.anyAction(M)){const ev=W.stepTick(M);
     for(const e of ev){if(e.k==='atk'){const v=M.units.find(u=>u.uid===e.e);if(v._A&&e.r!=='miss'&&e.r!=='block'){v._hits++;v._atk.add(e.a);}const a=M.units.find(u=>u.uid===e.a);if(a._A)a._struck++;}
      if(e.k==='bail'){const v=M.units.find(u=>u.uid===e.uid);if(!v._A||M.turn!==2)continue;st.d++;
        const en=M.units.filter(o=>o.alive&&o.side!==v.side&&Math.hypot(o.x-v.x,o.y-v.y)<=5).length,al=M.units.filter(o=>o.alive&&o.side===v.side&&o!==v&&Math.hypot(o.x-v.x,o.y-v.y)<=5).length;
        if(en>al+1)st.outnum++;if(v._struck)st.struck++;st.hitsBeforeDeath.push(v._hits);st.atkersOnIt.push(v._atk.size);}}}
   if(W.endTurn(M))break;}}
 const avg=a=>(a.reduce((x,y)=>x+y,0)/a.length).toFixed(2);
 return {turn2deaths:st.d,outnumbered:st.outnum,struckBeforeDeath:st.struck,avgHits:avg(st.hitsBeforeDeath),avgAttackers:avg(st.atkersOnIt)};}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    print(pg.evaluate(JS,60)); print('ERR',errs); b.close()
