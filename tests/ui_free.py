import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
    pg.click('#hKind button[data-v="rw"]');pg.wait_for_timeout(100)
    pg.click('#hRwMode button[data-v="free"]');pg.wait_for_timeout(150)
    print('blocks',pg.evaluate("document.querySelectorAll('#hRwFree .frteam').length"),'teamWrap hidden',pg.evaluate("document.querySelector('#hRwTeamWrap').hidden"))
    pg.click('#hNext');pg.wait_for_timeout(200);print('alert path ok (no crash)')
    pg.on('dialog',lambda d:d.dismiss())
    # pick a member manually then fill randomly
    pg.select_option('#hRwFree select[data-t="0"][data-i="0"]','tachikawa');pg.wait_for_timeout(100)
    pg.select_option('#hRwFree select[data-t="1"][data-i="0"]','tachikawa');pg.wait_for_timeout(100)
    print('after dup move',pg.evaluate("JSON.stringify(G.cfg.rwFree)"))
    pg.click('#hRwFreeRand');pg.wait_for_timeout(100)
    print('filled',pg.evaluate("JSON.stringify(G.cfg.rwFree.map(a=>a.map(m=>MEM[m][1])))"))
    pg.screenshot(path='./out_ui_free.png',full_page=True)
    pg.click('#hTim button[data-v="0"]');pg.click('#hNext');pg.wait_for_timeout(300)
    print('setup title',pg.inner_text('#sTitle'))
    pg.click('#sStart');pg.wait_for_timeout(400);pg.evaluate("ui.speed=3")
    for t in range(2):
        pg.click('#bAutoAll');pg.wait_for_timeout(50);pg.click('#bGo')
        pg.wait_for_function("()=>!document.querySelector('#modal').hidden||(G.M&&G.M.phase==='plan')",timeout=90000);pg.wait_for_timeout(150)
    print('turn',pg.evaluate("G.M.turn"),'matchup',pg.inner_text('.matchup')[:120])
    print('ERR',errs);b.close()
