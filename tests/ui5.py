import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hNext');pg.wait_for_timeout(200)
    # open 修1 details (P4) and put shield in main slot 3 -> enables full guard
    pg.click('#sUnits details[data-u="P4"] summary');pg.wait_for_timeout(100)
    pg.select_option('#tr-P4-M2','shield');pg.wait_for_timeout(150)
    print('chg:',pg.inner_text('#sChg'))
    # duplicate on same side -> message
    pg.select_option('#tr-P4-M2','raygust');pg.wait_for_timeout(150)
    print('dup msg:',pg.inner_text('#sChgNote')[:60])
    pg.select_option('#tr-P4-M2','shield');pg.wait_for_timeout(150)
    # option warning: put senku on 修 sub
    pg.select_option('#tr-P4-S1','senku');pg.wait_for_timeout(150)
    w=pg.query_selector('#sUnits details[data-u="P4"] .warnt')
    print('warn:', w.inner_text() if w else None)
    pg.locator('#sUnits details[data-u="P4"]').screenshot(path='./out_s_setup_osamu.png')
    pg.click('#sStart');pg.wait_for_timeout(300)
    def sel(uid):
        pg.click(f'#chips .chip[data-u="{uid}"]');pg.wait_for_timeout(80)
    def st(uid):return pg.evaluate(f"()=>{{const u=__wt.G.M.units.find(x=>x.uid==='{uid}');return [u.main,u.sub]}}")
    sel('P4'); print('osamu default',st('P4'), 'FG enabled:', not pg.evaluate("()=>document.querySelector('.stance button[data-st=fg]').disabled"))
    pg.click('.stance button[data-st="fg"]');pg.wait_for_timeout(80); print('osamu FG',st('P4'))
    sel('P0'); print('suwa default',st('P0'))
    pg.click('.stance button[data-st="fa"]');pg.wait_for_timeout(80); print('suwa FA',st('P0'))
    pg.click('.tchip[data-slot="sub"][data-t="star"]');pg.wait_for_timeout(80); print('suwa star',st('P0'))
    sel('P6'); pg.click('.stance button[data-st="fa"]');pg.wait_for_timeout(80); print('katori FA',st('P6'))
    pg.locator('#uCard').screenshot(path='./out_c_katori.png')
    sel('P2'); print('oki',st('P2'),'FA disabled:',pg.evaluate("()=>document.querySelector('.stance button[data-st=fa]').disabled"))
    pg.click('#bAutoAll');pg.click('#bGo');pg.click('#bSpeed')
    for i in range(120):
        if pg.evaluate("()=>__wt.G.M.phase+__wt.G.M.turn")=='plan2':break
        pg.wait_for_timeout(120)
    pg.screenshot(path='./out_s_turn2.png',full_page=False)
    print('turn',pg.evaluate("()=>__wt.G.M.phase+__wt.G.M.turn"),'ERRS',errs); b.close()
