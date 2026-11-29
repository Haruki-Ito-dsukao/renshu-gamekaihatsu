import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch( args=['--no-sandbox'])
    pg = b.new_page(viewport={'width':390,'height':844}, device_scale_factor=1)
    errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(GAME_URL); pg.wait_for_timeout(300)
    pg.click('#hMode button[data-v="league"]'); pg.click('#hNext'); pg.wait_for_timeout(300)
    print(pg.inner_text('#lTitle'), '|', pg.inner_text('#lNext'))
    pg.click('#lNext'); pg.wait_for_timeout(200); pg.click('#sStart'); pg.wait_for_timeout(200)
    # finish the match quickly by letting CPU play our side each turn
    for t in range(6):
        pg.evaluate("()=>{const M=__wt.G.M; __wt.aiPlan(M,'P',1);}")
        pg.click('#bGo'); pg.click('#bSpeed') if t==0 else None
        for i in range(200):
            st=pg.evaluate("()=>{const m=document.querySelector('#modal');return (!m.hidden)?'modal':(__wt.G.M?__wt.G.M.phase+__wt.G.M.turn:'none')}")
            if st=='modal' or st==f'plan{t+2}': break
            pg.wait_for_timeout(100)
        if st=='modal': break
    print('state', st, pg.inner_text('#mRes'), pg.inner_text('#mBody'))
    pg.click('#mOk'); pg.wait_for_timeout(1500)
    print(pg.inner_text('#lTitle'), '|', pg.inner_text('#lRecent')[:200])
    pg.screenshot(path='./out_s6_league.png', full_page=True)
    print('ERRS', errs)
    b.close()
