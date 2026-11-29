import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hRule button[data-v="1"]'); pg.click('#hNext');pg.wait_for_timeout(150)
    # change 4 units (limit used to be 2)
    for uid in ['P0','P1','P2','P3']:
        sel=pg.query_selector_all(f'#sUnits select[data-u="{uid}"]'); sel[-1].select_option('lightning' if uid in('P0','P1') else 'meteora'); pg.wait_for_timeout(60)
    print('changed:', pg.inner_text('#sChg'), '|', pg.inner_text('#sChgNote')[:40])
    # 修 dual raygust via setup? not needed. start
    pg.click('#sStart');pg.wait_for_timeout(300)
    print('P0 trig', pg.evaluate("()=>__wt.G.M.units.find(u=>u.uid==='P0').trig"))
    osa=pg.evaluate("()=>__wt.G.M.units.find(u=>u.mid==='osamu').uid")
    pg.click(f'#chips .chip[data-u="{osa}"]');pg.wait_for_timeout(80)
    print('osamu default', pg.evaluate(f"()=>{{const u=__wt.G.M.units.find(x=>x.uid==='{osa}');return [u.main,u.sub]}}"))
    pg.click('.stance button[data-st="dr"]');pg.wait_for_timeout(80)
    print('osamu DR', pg.evaluate(f"()=>{{const u=__wt.G.M.units.find(x=>x.uid==='{osa}');return [u.main,u.sub]}}"), pg.inner_text('.mode.fg'))
    pg.locator('#uCard').screenshot(path='./out_c_dr.png')
    # engine check: DR unit attacks and guards
    r=pg.evaluate("""()=>{const W=__wt;const M=W.newMatch(1,10,9,{});const mu=M.units.find(u=>u.mid==='murakami');const foe=M.units.find(u=>u.side==='E'&&u.mid==='kashio');
      mu.main='raygust';mu.sub='raygust';mu.x=6;mu.y=7;mu.f=0;foe.x=6;foe.y=6;foe.f=4;foe.main='kogetsu';foe.sub='shield';
      for(const u of M.units)if(u!==mu&&u!==foe){u.alive=false;}
      let log=[];for(let i=0;i<6;i++){for(const e of W.stepTick(M))if(e.k==='atk')log.push((e.a===mu.uid?'村上':'樫尾')+':'+e.t+':'+e.r+':'+(e.d||0));}
      return log;}""")
    print('duel', r)
    print('ERRS',errs); b.close()
