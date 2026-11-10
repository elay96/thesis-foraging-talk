import json, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent.parent
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1920,"height":1132})
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto((here/"Grove_Bento.html").as_uri()); pg.wait_for_timeout(700)
    n=pg.evaluate("DECK.length")
    for i in range(n):
        pg.evaluate("i=>{si=i;render(true)}", i); pg.wait_for_timeout(250)
        pg.evaluate("""() => { document.getAnimations().forEach(a=>{
          const d=a.effect&&a.effect.getTiming&&a.effect.getTiming().duration;
          if(typeof d==='number'&&isFinite(d)){a.currentTime=d*0.62;a.pause();}}); }""")
        pg.wait_for_timeout(250)
        pg.locator("#frame").screenshot(path=str(here/("shotsB/%02d.png"%(i+1))))
    over=pg.evaluate("""() => { const out=[];
      document.querySelectorAll('.sl').forEach((s,i)=>{
        const was=s.classList.contains('on'); s.classList.add('on');
        const f=document.getElementById('frame').getBoundingClientRect();
        s.querySelectorAll('.cell, .cell *').forEach(el=>{
          const r=el.getBoundingClientRect();
          const l=r.left-f.left,t=r.top-f.top,rr=r.right-f.left,bb=r.bottom-f.top;
          if(r.width&&r.height&&(l<-1||t<-1||rr>1921||bb>1081))
            out.push({slide:i+1, cls:(typeof el.className==='string'?el.className:el.tagName),
                      box:[Math.round(l),Math.round(t),Math.round(rr),Math.round(bb)]});
        });
        if(!was) s.classList.remove('on');
      }); return out; }""")
    # text that spills out of its own cell
    spill=pg.evaluate("""() => { const out=[];
      document.querySelectorAll('.sl').forEach((s,i)=>{
        const was=s.classList.contains('on'); s.classList.add('on');
        s.querySelectorAll('.cell').forEach(c=>{
          const cr=c.getBoundingClientRect();
          c.querySelectorAll('.hl,.st,.vis,.nm,.nw').forEach(el=>{
            const r=el.getBoundingClientRect();
            if(r.bottom>cr.bottom-10||r.right>cr.right-10)
              out.push({slide:i+1, cls:el.className,
                        over:[Math.round(r.right-(cr.right-46)),Math.round(r.bottom-(cr.bottom-46))]});
          });
        });
        if(!was) s.classList.remove('on');
      }); return out; }""")
    b.close()
print("errors:", errs or "none")
print("frame overflow:", json.dumps(over, indent=1))
print("cell spill:", json.dumps(spill, indent=1))
