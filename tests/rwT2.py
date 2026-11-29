import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hKind button[data-v="rw"]');print('default pressed:',pg.evaluate("()=>document.querySelector('#hRwT button[aria-pressed=true]').dataset.v"))
    pg.click('#hRwT button[data-v="15"]');pg.click('#hNext');pg.wait_for_timeout(200);print(pg.inner_text('#sKick'))
    pg.click('#sStart');pg.wait_for_timeout(300);print('HUD turn:',pg.inner_text('#hTurn'))
    print('ERR',errs);b.close()
