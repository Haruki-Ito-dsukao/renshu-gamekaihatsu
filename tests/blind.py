import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS = """() => {
  const W=__wt; const by={}; const killsByRole={}; const deathsByRole={}, countRole={};
  const role=u=>{const ks=u.trig.map(t=>({egret:1,ibis:1,lightning:1}[t]?'N':''));return ks.includes('N')?'N':(u.trig.some(t=>['kogetsu','scorpion','senku','raygust'].includes(t))?'A':'S');};
  for(let i=0;i<30;i++){
    const a=1+(i%11), b0=1+((i+4)%11), b=b0===a?((a%11)+1):b0;
    const M=W.newMatch(1,a,b,{lvl:1});
    for(const u of M.units){countRole[role(u)]=(countRole[role(u)]||0)+1;}
    for(let g=0;g<20;g++){
      W.aiPlan(M,'P',1);W.aiPlan(M,'E',1);
      while(M.tick<15&&W.anyAction(M)){
        const ev=W.stepTick(M);
        for(const e of ev){ if(e.k==='atk'&&e.blind&&e.r!=='miss'){const t=M.units.find(u=>u.uid===e.e);const k=role(t)+'/'+(t.sub||'-');by[k]=(by[k]||0)+1;}
          if(e.k==='bail'){const t=M.units.find(u=>u.uid===e.uid);deathsByRole[role(t)]=(deathsByRole[role(t)]||0)+1;} }
      }
      if(W.endTurn(M))break;
    }
  }
  return {by,deathsByRole,countRole};
}"""
with sync_playwright() as p:
    b = p.chromium.launch( args=['--no-sandbox'])
    pg = b.new_page(); pg.goto(GAME_URL); pg.wait_for_timeout(300)
    print(json.dumps(pg.evaluate(JS), ensure_ascii=False))
    b.close()
