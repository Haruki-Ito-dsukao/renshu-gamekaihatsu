import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hKind button[data-v="rw"]');pg.select_option('#hRwTeam','katori');pg.click('#hNext');pg.wait_for_timeout(200)
    pg.evaluate("for(const d of document.querySelectorAll('#sUnits details'))d.open=true");
    print('apt selects:',pg.evaluate("document.querySelectorAll('#sUnits select.apt').length"),pg.evaluate("[...document.querySelectorAll('#sUnits .aptsel .sl')].map(x=>x.textContent)"))
    pg.select_option('#sUnits select.apt','pistolApt');pg.wait_for_timeout(100)
    pg.click('#sStart');pg.wait_for_timeout(300)
    print('katori:',pg.evaluate("(()=>{const u=G.M.units.find(u=>u.mid==='katori');return [u.ap,u.apt,u.sk.join(',')]})()"))
    print('ERR',errs);b.close()
