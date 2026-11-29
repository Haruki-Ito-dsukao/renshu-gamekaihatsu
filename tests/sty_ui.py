import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hKind button[data-v="rw"]');print(repr(pg.inner_text('#hRwStyle')),pg.is_visible('#hRwStyle'))
    pg.select_option('#hRwTeam','azuma');pg.wait_for_timeout(50);print(pg.inner_text('#hRwStyle'))
    pg.select_option('#hRwTeam','kakizaki');pg.wait_for_timeout(50);print(pg.inner_text('#hRwStyle'))
    print('ERR',errs);b.close()
