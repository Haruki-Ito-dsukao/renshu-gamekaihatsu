import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const W=__wt;const st={matches:0,withHolder:0,silShots:0,silBlind:0,stealthKills:0,allKills:0,holderKills:0,holderDeaths:0,holderUnits:0,blindDmg:[],vitalKills:0,toma:0};
 for(let i=0;i<120;i++){const a=1+(i%11),b0=1+((i*7+3)%11),b=b0===a?((a%11)+1):b0;const M=W.newMatch(1+(i%3),a,b,{lvl:2});st.matches++;st.units=(st.units||0)+M.units.length;
  const H=M.units.filter(u=>u.sk.includes('stealthShot'));if(H.length)st.withHolder++;st.holderUnits+=H.length;const hs=new Set(H.map(u=>u.uid));
  for(let g=0;g<6;g++){W.aiPlan(M,'P',2);W.aiPlan(M,'E',2);
   while(M.tick<15&&W.anyAction(M)){const ev=W.stepTick(M);const last={};
     for(const e of ev){if(e.k==='atk'&&!e.splash){last[e.e]=e;
        if(/サイレンサー/.test(e.n)){st.silShots++;if(e.blind)st.silBlind++;}
        if(e.stealth)st.stealthKills++;if(e.vital)st.vitalKills++;
        if(e.blind&&!e.stealth&&!e.vital&&e.d>0&&e.d<99)st.blindDmg.push(e.d);}
      if(e.k==='bail'){st.allKills++;const l=last[e.uid];if(l)st.attrib=(st.attrib||0)+1;if(l&&hs.has(l.a))st.holderKills++;if(hs.has(e.uid))st.holderDeaths++;}}}
   if(W.endTurn(M))break;}}
 const bd=st.blindDmg;st.blindAvg=bd.length?(bd.reduce((a,b)=>a+b,0)/bd.length).toFixed(1):0;st.blindN=bd.length;delete st.blindDmg;
 const hp=[];for(const k in W.TEAMS||{});return st;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    print(pg.evaluate(JS)); print('ERR',errs); b.close()
