import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(GAME_URL);pg.wait_for_timeout(300)
    pg.click('#hRule button[data-v="3"]');pg.click('#hNext');pg.wait_for_timeout(200);pg.click('#sStart');pg.wait_for_timeout(300)
    info=pg.evaluate("""()=>{const M=G.M;stopTimer();
      for(let g=0;g<6;g++){aiPlan(M,'P',2);aiPlan(M,'E',2);M.phase='exec';recFrame(M,[],true);
        while(M.tick<TICKS&&anyAction(M)){const ev=stepTick(M);recFrame(M,ev,false);}
        if(endTurn(M))break;}
      recFinish(M);renderHud();draw();showResult();
      return {frames:M.rec.frames.length,bytes:JSON.stringify(M.rec).length,res:M.rec.res,score:M.rec.score,saved:loadReplays().length};}""")
    print(info)
    pg.click('#mReplay');pg.wait_for_timeout(300)
    print('pos',pg.inner_text('#rPos'),'| hud',pg.inner_text('#hTurn'),pg.inner_text('#hP'),pg.inner_text('#hE'))
    pg.click('#rNextT');pg.wait_for_timeout(100);pg.click('#rNext');pg.wait_for_timeout(100);pg.click('#rNext');pg.wait_for_timeout(900)
    print('pos',pg.inner_text('#rPos'))
    pg.click('#rSpeed');pg.click('#rSpeed');pg.click('#rPlay');pg.wait_for_timeout(2500)
    print('playing',pg.inner_text('#rPos'),pg.inner_text('#rPlay'))
    pg.click('#rPlay');pg.wait_for_timeout(300)
    pg.evaluate("window.scrollTo(0,0)");pg.wait_for_timeout(200)
    pg.screenshot(path='./out_rp1.png',full_page=True)
    pg.click('#rView button[data-v="own"]');pg.wait_for_timeout(200)
    pg.locator('#cv').screenshot(path='./out_rp2.png')
    # seek to end
    pg.evaluate("()=>{const s=document.querySelector('#rSeek');s.value=s.max;s.dispatchEvent(new Event('input'))}");pg.wait_for_timeout(200)
    print('end',pg.inner_text('#rPos'),pg.inner_text('#hP'),pg.inner_text('#hE'),pg.inner_text('#rPlay'))
    pg.click('#rClose');pg.wait_for_timeout(300)
    print('modal back:',pg.evaluate("()=>!document.querySelector('#modal').hidden"),pg.inner_text('#mRes'))
    pg.click('#mHome');pg.wait_for_timeout(300)
    print('home replay btn hidden:',pg.evaluate("()=>document.querySelector('#hReplay').hidden"))
    pg.click('#hReplay');pg.wait_for_timeout(100);print(pg.inner_text('#hReplayList'))
    pg.click('#hReplayList button');pg.wait_for_timeout(300);print('opened',pg.inner_text('#rPos'))
    pg.click('#rClose');pg.wait_for_timeout(200);print('scr',pg.evaluate("()=>G.scr"))
    print('ERR',errs);b.close()
