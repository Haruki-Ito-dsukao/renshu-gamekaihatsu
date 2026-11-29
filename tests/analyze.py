import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS = """(rule) => {
  const W=__wt; const st={atk:0,hit:0,miss:0,block:0,brk:0,blind:0,blindHit:0,dmg:0,kills:0,byKind:{},killTurn:[0,0,0,0,0,0,0],res:{W:0,D:0,L:0},surv:0,units:0};
  const n=rule===3?10:30;
  for(let i=0;i<n;i++){
    const a=1+(i%11), b0=1+((i+4)%11), b=b0===a?((a%11)+1):b0;
    const M=W.newMatch(rule,a,b,{lvl:1});
    for(let g=0;g<20;g++){
      W.aiPlan(M,'P',1);W.aiPlan(M,'E',1);
      while(M.tick<15&&W.anyAction(M)){
        const ev=W.stepTick(M);
        for(const e of ev){
          if(e.k==='atk'&&!e.splash){st.atk++;const k=e.t;st.byKind[k]=st.byKind[k]||{n:0,dmg:0};st.byKind[k].n++;
            if(e.blind)st.blind++;
            if(e.r==='miss')st.miss++;else if(e.r==='block')st.block++;else if(e.r==='break'){st.brk++;st.dmg+=e.d;st.byKind[k].dmg+=e.d}else if(e.r==='hit'){st.hit++;st.dmg+=e.d;st.byKind[k].dmg+=e.d;if(e.blind)st.blindHit++;}}
          if(e.k==='bail'){st.kills++;st.killTurn[M.turn]++;}
        }
      }
      if(W.endTurn(M))break;
    }
    const r=W.evalResult(M);st.res[r.res]++;st.surv+=r.p+r.e;st.units+=M.units.length;
  }
  st.survRate=st.surv/st.units; st.perMatchAtk=st.atk/n;
  return st;
}"""
with sync_playwright() as p:
    b = p.chromium.launch( args=['--no-sandbox'])
    pg = b.new_page()
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    for rule in [1,2,3]:
        r=pg.evaluate(JS, rule)
        bk={k:(v['n'],round(v['dmg']/max(1,v['n']),1)) for k,v in sorted(r['byKind'].items(), key=lambda kv:-kv[1]['n'])}
        print(rule, {k:r[k] for k in ['atk','hit','miss','block','brk','blind','blindHit','kills','res','perMatchAtk']}, 'surv%.2f'%r['survRate'], 'killTurn',r['killTurn'])
        print('  byKind', bk)
    b.close()
