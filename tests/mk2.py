import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(200)
    pg.click('#hMake');pg.click('#mkNew');pg.select_option('#mkSkills select[data-i="0"]','kogetsuApt');pg.select_option('#mkSkills select[data-i="1"]','legs')
    print(pg.inner_text('#mkDerived').split('\n')[0]);print('MEM leak:', pg.evaluate("'__mk' in MEM"));print('ERR',errs);b.close()
