import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.evaluate("localStorage.clear()")
    pg.click('#hKind button[data-v="rw"]');pg.click('#hRwN button[data-v="3"]');pg.select_option('#hRwMap','river');pg.click('#hRwWx button[data-v="storm"]');pg.click('#hTim button[data-v="0"]')
    pg.click('#hNext');pg.wait_for_timeout(200);print('setup:',pg.inner_text('#sKick'),'|',pg.inner_text('#sTitle'))
    pg.click('#sStart');pg.wait_for_timeout(300);pg.evaluate("ui.speed=3")
    for t in range(20):
        if pg.evaluate("()=>!document.querySelector('#modal').hidden"):break
        pg.click('#bAutoAll');pg.wait_for_timeout(50);pg.click('#bGo')
        pg.wait_for_function("()=>!document.querySelector('#modal').hidden||(G.M&&G.M.phase==='plan')",timeout=90000);pg.wait_for_timeout(150)
    print('result:',pg.inner_text('#mRes'),'|',pg.inner_text('#mBody').replace('\n',' / '))
    pg.screenshot(path='./out_rw_result.png')
    pg.click('#mReplay');pg.wait_for_timeout(300);pg.click('#rNextT');pg.wait_for_timeout(100)
    print('replay:',pg.inner_text('#rPos'),'|',pg.inner_text('.matchup').replace('\n',' '))
    pg.click('#rClose');pg.wait_for_timeout(200);print('modal again:',pg.evaluate("()=>!document.querySelector('#modal').hidden"))
    pg.click('#mHome');pg.wait_for_timeout(200);pg.click('#hReplay');print('list:',pg.inner_text('#hReplayList').replace('\n',' '))
    # exam match after rw: matchup restored?
    pg.click('#hKind button[data-v="exam"]');pg.click('#hNext');pg.wait_for_timeout(200);pg.click('#sStart');pg.wait_for_timeout(300)
    print('exam matchup:',pg.inner_text('.matchup').replace('\n',' '),'| score',pg.inner_text('#hP'),pg.inner_text('#hE'))
    print('ERR',errs);b.close()
