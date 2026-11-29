import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.evaluate("localStorage.clear()")
    pg.click('#hTim button[data-v="0"]');pg.click('#hNext');pg.wait_for_timeout(200);pg.click('#sStart');pg.wait_for_timeout(300)
    pg.evaluate("ui.speed=3")
    for t in range(6):
        if pg.evaluate("()=>!document.querySelector('#modal').hidden"):break
        pg.click('#bAutoAll');pg.wait_for_timeout(100);pg.click('#bGo')
        pg.wait_for_function("()=>!document.querySelector('#modal').hidden||(G.M&&G.M.phase==='plan')",timeout=60000)
        pg.wait_for_timeout(200)
    print('modal',pg.evaluate("()=>!document.querySelector('#modal').hidden"),pg.evaluate("()=>G.M.rec.frames.length"),pg.evaluate("()=>document.querySelector('#mBtns').innerText"))
    print('saved',pg.evaluate("()=>loadReplays().length"))
    pg.click('#mReplay');pg.wait_for_timeout(200);pg.click('#rPlay');pg.wait_for_timeout(1500);print(pg.inner_text('#rPos'))
    print('quit row visible',pg.evaluate("()=>getComputedStyle(document.querySelector('#bQuitRow')).display"))
    print('ERR',errs);b.close()
