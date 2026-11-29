import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
JS="""()=>{const out=[];const W=__wt;const M=W.newMatch(1,7,9,{});
 // every member: can each attack trigger be doubled via engine helpers?
 const seen=new Set();
 for(const T of W.TEAMS)for(const mid of T.m){if(seen.has(mid))continue;seen.add(mid);
   const u=M.units[0];}
 return 'ok';}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hNext');pg.wait_for_timeout(150)
    # setup: try to put scorpion into a second slot of 香1
    uid=pg.evaluate("()=>{const r=[...document.querySelectorAll('#sUnits .urow')];return r.map(x=>x.querySelector('.badge').textContent)}")
    sel=pg.query_selector_all('#sUnits select[data-u="P6"]')
    print('P6 slots', [s.input_value() for s in sel])
    sel[1].select_option('scorpion'); pg.wait_for_timeout(100)
    print('setup msg:', pg.inner_text('#sChgNote'))
    pg.click('#sStart');pg.wait_for_timeout(300)
    # battle: 隠岐 stance FA
    oki=pg.evaluate("()=>__wt.G.M.units.find(u=>u.mid==='oki').uid")
    pg.click(f'#chips .chip[data-u="{oki}"]');pg.wait_for_timeout(100)
    dis=pg.evaluate("()=>document.querySelector('.stance button[data-st=fa]').disabled")
    if not dis: pg.click('.stance button[data-st="fa"]')
    print('oki FA disabled?',dis, pg.evaluate("(id)=>{const u=__wt.G.M.units.find(x=>x.uid===id);return [u.main,u.sub]}",oki))
    osa=pg.evaluate("()=>__wt.G.M.units.find(u=>u.mid==='osamu').uid")
    pg.click(f'#chips .chip[data-u="{osa}"]');pg.wait_for_timeout(100)
    pg.click('.tchip[data-slot="main"][data-t="raygust"]'); pg.click('.tchip[data-slot="sub"][data-t="raygust"]')
    print('osamu raygust x2:', pg.evaluate("(id)=>{const u=__wt.G.M.units.find(x=>x.uid===id);return [u.main,u.sub]}",osa))
    print('ERRS',errs); b.close()
