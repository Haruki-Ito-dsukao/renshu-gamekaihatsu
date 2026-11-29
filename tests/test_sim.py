import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json, time, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch( args=['--no-sandbox'])
    pg = b.new_page(viewport={'width':390,'height':844}, device_scale_factor=2)
    errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
    pg.goto(GAME_URL)
    pg.wait_for_timeout(500)
    res = pg.evaluate("""() => {
      const out={};
      for (const rule of [1,2,3]) {
        const t0=performance.now(); const tally={W:0,D:0,L:0}; const diffs=[]; let survP=0,survE=0;
        const n = rule===3?12:30;
        for(let i=0;i<n;i++){
          const a=1+(i%11), b=1+((i+3)%11);
          const r=__wt.simMatch(rule,a,b===a?((a%11)+1):b,1);
          tally[r.res]++; diffs.push(r.d); survP+=r.p; survE+=r.e;
        }
        out[rule]={tally, avgMs:(performance.now()-t0)/n, avgP:survP/n, avgE:survE/n, diffs:diffs.slice(0,15)};
      }
      return out;
    }""")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print('ERRS', errs[:10])
    b.close()
