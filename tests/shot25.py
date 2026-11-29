import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2);errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300);pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hKind button[data-v="rw"]');pg.select_option('#hRwMap','river');pg.click('#hTim button[data-v="0"]')
    print('turn btns:',pg.inner_text('#hRwT'),'cfg:',pg.evaluate("G.cfg.rwT"))
    pg.click('#hNext');pg.wait_for_timeout(200);pg.click('#sStart');pg.wait_for_timeout(400)
    print('map',pg.evaluate("[G.M.map.W,G.M.map.H,ui.cs,G.M.maxT]"))
    pg.screenshot(path='./out_rw25.png')
    pg.click('#bAutoAll');pg.click('#bGo');pg.wait_for_function("()=>!document.querySelector('#modal').hidden||(G.M&&G.M.phase==='plan')",timeout=90000)
    pg.click('#bAutoAll');pg.click('#bGo');pg.wait_for_function("()=>!document.querySelector('#modal').hidden||(G.M&&G.M.phase==='plan'&&G.M.turn===3)",timeout=90000)
    pg.screenshot(path='./out_rw25b.png');print('ERR',errs);b.close()
