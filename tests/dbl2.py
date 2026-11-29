import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hNext');pg.wait_for_timeout(150)
    sel=pg.query_selector_all('#sUnits select[data-u="P6"]'); sel[1].select_option('scorpion'); pg.wait_for_timeout(150)
    print('setup msg:', pg.inner_text('#sChgNote'))
    sel=pg.query_selector_all('#sUnits select[data-u="P2"]'); sel[3].select_option('egret'); pg.wait_for_timeout(150)
    print('setup msg2:', pg.inner_text('#sChgNote'))
    pg.click('#sStart');pg.wait_for_timeout(300)
    def mm(mid):
        uid=pg.evaluate(f"()=>__wt.G.M.units.find(u=>u.mid==='{mid}').uid")
        pg.click(f'#chips .chip[data-u="{uid}"]');pg.wait_for_timeout(80); return uid
    oki=mm('oki'); print('oki FA disabled:', pg.evaluate("()=>document.querySelector('.stance button[data-st=fa]').disabled"))
    pg.click('.tchip[data-slot="sub"][data-t="egret"]'); pg.wait_for_timeout(80)
    print('oki egret both ->', pg.evaluate(f"()=>{{const u=__wt.G.M.units.find(x=>x.uid==='{oki}');return [u.main,u.sub]}}"), '|', pg.inner_text('.mode.warn') if pg.query_selector('.mode.warn') else '-')
    osa=mm('osamu'); pg.click('.tchip[data-slot="main"][data-t="raygust"]'); pg.click('.tchip[data-slot="sub"][data-t="raygust"]'); pg.wait_for_timeout(80)
    print('osamu raygust x2 ->', pg.evaluate(f"()=>{{const u=__wt.G.M.units.find(x=>x.uid==='{osa}');return [u.main,u.sub]}}"))
    pg.click('.stance button[data-st="fa"]'); pg.wait_for_timeout(80)
    print('osamu FA ->', pg.evaluate(f"()=>{{const u=__wt.G.M.units.find(x=>x.uid==='{osa}');return [u.main,u.sub]}}"))
    k=mm('katori'); pg.click('.tchip[data-slot="sub"][data-t="scorpion"]'); pg.wait_for_timeout(80)
    print('katori scorpion both ->', pg.evaluate(f"()=>{{const u=__wt.G.M.units.find(x=>x.uid==='{k}');return [u.main,u.sub]}}"))
    pg.locator('#uCard').screenshot(path='./out_c_dual.png')
    print('ERRS',errs); b.close()
