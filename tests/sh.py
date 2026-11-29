import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    print(pg.evaluate("""()=>{const out=[];const M=__wt.newMatch(1,1,2,{lvl:2});const seen=new Set();
      for(const u of M.units){if(seen.has(u.name))continue;seen.add(u.name);fixActive(u);
        const ps=profiles(u).map(p=>p.n+':'+(p.pw*DMG).toFixed(1));const sh=SIDES.map(sd=>live(u,sd)).filter(isGuardT).map(t=>TRIG[t].n+':'+guardBase(u,t).toFixed(1));
        out.push(u.name+' | '+ps.join(', ')+' | '+sh.join(', '));}
      return out.join('\\n');}"""))
    b.close()
