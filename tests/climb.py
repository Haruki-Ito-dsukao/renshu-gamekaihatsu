import pathlib
GAME_URL=(pathlib.Path(__file__).resolve().parent.parent/'wt-sim.html').as_uri()
import json
from playwright.sync_api import sync_playwright
JS=r"""()=>{const out=[];for(const key of Object.keys(RW_MAPS)){for(const sz of [25,31]){const m=rwMap(key,sz);const{W,H}=m;
  const reach=new Uint8Array(W*H);const q=[];for(let i=0;i<W*H;i++)if(m.h[i]===0&&m.t[i]!=='water'){reach[i]=1;q.push(i);}
  while(q.length){const i=q.pop();const x=i%W,y=(i/W)|0;for(const[dx,dy]of DIRS){const nx=x+dx,ny=y+dy;if(nx<0||ny<0||nx>=W||ny>=H)continue;const j=ny*W+nx;if(reach[j])continue;if(m.h[j]-m.h[i]>2&&!CLX.on)continue;reach[j]=1;q.push(j);}}
  const byH={};let un=0;for(let i=0;i<W*H;i++){const h=m.h[i];if(h>=2){byH[h]=byH[h]||[0,0];byH[h][0]++;if(!reach[i]){byH[h][1]++;un++;}}}
  out.push({map:RW_MAPS[key].n||key,size:sz,unreach:un,byH});}}return out;}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-sandbox'])
    pg=b.new_page();pg.goto(GAME_URL);pg.wait_for_timeout(300)
    for r in pg.evaluate(JS):
        if r['size']==31:print(r['map'],'登れないマス',r['unreach'],' 高さ別[全体,登れない]',r['byH'])
    b.close()
