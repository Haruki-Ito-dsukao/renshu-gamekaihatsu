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
    pg.select_option('#hRwTeam','ninomiya');pg.wait_for_timeout(100);pg.click('#hTim button[data-v="0"]')
    pg.click('#hNext');pg.wait_for_timeout(200);pg.click('#sStart');pg.wait_for_timeout(400);pg.evaluate("ui.speed=3")
    found=False
    for t in range(12):
        n=pg.evaluate("(ui.vis&&ui.vis.alert)?ui.vis.alert.length:-1")
        if n>0:found=True;break
        pg.click('#bAutoAll');pg.wait_for_timeout(50);pg.click('#bGo')
        pg.wait_for_function("()=>!document.querySelector('#modal').hidden||(G.M&&G.M.phase==='plan')",timeout=90000);pg.wait_for_timeout(150)
        if pg.evaluate("()=>!document.querySelector('#modal').hidden"):break
    print('turn',pg.evaluate("G.M.turn"),'alerts',pg.evaluate("ui.vis&&ui.vis.alert"),'found',found)
    if found:
        a=pg.evaluate("ui.vis.alert[0]");pg.evaluate(f"(()=>{{const b=document.querySelector('#board');b.scrollLeft=Math.max(0,{a['x']}*ui.cs-b.clientWidth/2);}})()");pg.wait_for_timeout(200)
        el=pg.query_selector('#board');el.screenshot(path='./out_op_alert.png')
    print('ERR',errs);b.close()
