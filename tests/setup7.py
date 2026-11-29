import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.select_option('#hTeam','7');pg.click('#hNext');pg.wait_for_timeout(200)
    uid=pg.evaluate("()=>[...document.querySelectorAll('#sUnits details')].find(d=>d.textContent.includes('香取')).dataset.u")
    pg.click(f'#sUnits details[data-u="{uid}"] summary');pg.wait_for_timeout(100)
    pg.locator(f'#sUnits details[data-u="{uid}"]').screenshot(path='./out_su_katori.png')
    pg.select_option(f'#sUnits details[data-u="{uid}"] select.apt[data-i="1"]','chamApt');pg.wait_for_timeout(150)
    pg.click('#sStart');pg.wait_for_timeout(300)
    print(pg.evaluate("()=>G.M.units.filter(u=>u.name.startsWith('香取')).map(u=>[u.side,u.ap,u.sk.join(',')])"))
    us=pg.evaluate("()=>G.M.units.filter(u=>u.side==='P'&&u.name.startsWith('諏訪')).map(u=>u.uid)")
    pg.click(f'#chips .chip[data-u="{us[0]}"]');pg.wait_for_timeout(100)
    print(pg.inner_text('#uCard .skills'))
    print('ERR',errs);b.close()
