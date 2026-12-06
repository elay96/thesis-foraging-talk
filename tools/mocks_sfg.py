"""Builds mocks/Mocks_SFG.html: the spatial task redrawn from the recording, in
   three degrees of fidelity to the original screen capture."""
import base64, json, pathlib, re

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()
head = src[:src.index("</head>")]
body = src[src.index("<script>")+len("<script>"):
           src.index("/* ---------------- engine ---------------- */")]

MOCKCSS = """
<style>
html,body{background:#0E1113;overflow:auto;height:auto}
#wrap{max-width:1500px;margin:0 auto;padding:56px 32px 120px}
.top h1{color:#fff;font-size:40px;font-weight:600;letter-spacing:-.02em}
.top p{color:#9AA3AC;font-size:20px;line-height:1.55;margin-top:14px;max-width:1040px}
.mock{margin-top:52px}
.lab{display:flex;align-items:baseline;gap:18px}
.lab b{color:#F3DC45;font-size:30px;font-weight:700}
.lab h3{color:#fff;font-size:30px;font-weight:600;letter-spacing:-.02em}
.why{color:#9AA3AC;font-size:19px;line-height:1.6;margin:12px 0 22px;max-width:1040px}
.stage{position:relative;width:100%;aspect-ratio:16/9;border-radius:18px;overflow:hidden;
  background:#fff;box-shadow:0 26px 70px rgba(0,0,0,.5)}
.mframe{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}
.mframe .sl{position:absolute;inset:0;opacity:1;visibility:visible;background:#fff}
.mframe .st{opacity:1}

/* the task, as the participant sees it */
.sfgf{display:flex;flex-direction:column;align-items:center;gap:22px}
.sfghd{width:100%;background:#FFFFFF;border-radius:18px;height:74px;display:flex;
  align-items:center;padding:0 34px;box-shadow:0 3px 10px rgba(14,17,19,.06);
  font-size:23px;letter-spacing:.02em}
.sfghd .rd{color:#3F6BF5;font-weight:700;letter-spacing:.11em;font-size:20px}
.sfghd .mid{flex:1;text-align:center;color:#5C646C}
.sfghd .mid b{color:#111315;font-weight:700}
.sfghd .tm{color:#3F6BF5;font-weight:700;font-variant-numeric:tabular-nums;
  letter-spacing:.06em}
.sfga{position:relative;border-radius:22px;overflow:hidden;background:#05070A}
.sfga svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.sfga .mk{position:absolute;left:0;top:0;offset-rotate:auto;z-index:3}
.sfga .mk svg{position:static;width:100%;height:auto}
.sfga .mk path{fill:#F2E84B}
.sl.on .sfga .mk{animation:go var(--dur) linear infinite}
.px{opacity:0}
.sl.on .sfga .px{animation-duration:var(--dur);animation-timing-function:linear;
  animation-iteration-count:infinite}
.sfgcap{font-size:36px;font-weight:600;color:var(--ink)}
</style>
"""

DESIGNS = r"""
const SFGPX = __SFGPX__;

/* one arena, drawn from the log: a black field, the resources that the forager
   actually swept lighting up cell by cell, and the yellow forager on the real
   path. chrome adds the header the participant sees. */
function sfgPx(mode, size, chrome, dur){
  const g = (mode==='c' ? SFGPX.C : SFGPX.D), CELL = g.g, S = 760;
  const found = g.t;
  let px = '';
  g.c.forEach(function(q){
    px += '<rect class="px b'+q[2]+'" x="'+(q[0]*CELL).toFixed(1)+'" y="'+
          (q[1]*CELL).toFixed(1)+'" width="'+(CELL+0.6).toFixed(2)+'" height="'+
          (CELL+0.6).toFixed(2)+'" fill="#7D86D6"/>';
  });
  const hd = chrome ? '<div class="sfghd"><span class="rd">ROUND 1 OF 1</span>'+
      '<span class="mid">Found: <b class="sfgn" data-k="'+g.k.join(',')+'">0</b>'+
      ' / 1200</span>'+
      '<span class="tm sfgt">0:30</span></div>' : '';
  return '<div class="sfgf" style="--dur:'+dur+'s;width:'+(chrome?Math.round(size*1.26):size)+
    'px">'+hd+
    '<div class="sfga" style="width:'+size+'px;height:'+size+'px">'+
      '<svg viewBox="0 0 '+S+' '+S+'">'+px+'</svg>'+
      '<div class="mk" style="width:26px;margin:-13px 0 0 -13px;offset-path:path(\''+
        g.p+'\')"><svg viewBox="0 0 24 24"><path d="M21 12 L5 4.5 L5 19.5 Z"/></svg></div>'+
    '</div></div>';
}

function sfgSlide(chrome, size){
  return cell({x:M,y:M,w:1792,h:952,size:'col',
    hl:'The Spatial Search Task',
    body:'<div class="sfgv">'+
      '<figure>'+sfgPx('c',size,chrome,30)+'<figcaption>Clumpy</figcaption></figure>'+
      '<figure>'+sfgPx('d',size,chrome,30)+'<figcaption>Diffuse</figcaption></figure>'+
      '</div>'});
}

const MOCKS=[
['A','כמו הסרטון, עם הכותרת',
 'הכותרת הלבנה, המונה שעולה והשעון שיורד, הזירה השחורה, המשאבים שנדלקים תא אחר תא בדיוק במקום שבו השחקן עבר, והמשולש הצהוב על המסלול האמיתי.',
 sfgSlide(true,548)],
['B','בלי הכותרת, זירה גדולה',
 'אותה אנימציה בדיוק, בלי שורת המונה. הזירה גדולה ב-19 אחוז, וזה מה שנראה מהשורה האחרונה בחדר.',
 sfgSlide(false,654)]
];
"""

BODY = """
</head>
<body>
<div id="wrap">
  <div class="top">
    <h1>&#1513;&#1511;&#1507; 8 &mdash; &#1492;&#1502;&#1513;&#1497;&#1502;&#1492; &#1492;&#1502;&#1512;&#1495;&#1489;&#1497;&#1514;</h1>
    <p>&#1513;&#1511;&#1508;&#1497;&#1501; &#1495;&#1497;&#1497;&#1501;. &#1492;&#1488;&#1504;&#1497;&#1502;&#1510;&#1497;&#1492; &#1512;&#1510;&#1492; &#1489;&#1500;&#1493;&#1500;&#1488;&#1492; &#1513;&#1500; 30 &#1513;&#1504;&#1497;&#1493;&#1514;.</p>
  </div>
</div>
<script>
"""

TAIL = """
(function(){
  let css='';
  for(let b=0;b<120;b++){
    const s=(b/120*100);
    css+='@keyframes px'+b+'{0%,'+s.toFixed(3)+'%{opacity:0}'+
         (s+0.2).toFixed(3)+'%,100%{opacity:1}}'+
         '.sl.on .sfga .px.b'+b+'{animation-name:px'+b+'}';
  }
  const st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
})();
(function(){
  const w=document.getElementById('wrap');
  w.insertAdjacentHTML('beforeend', MOCKS.map(function(m){
    return '<div class="mock"><div class="lab"><b>'+m[0]+'</b><h3>'+m[1]+'</h3></div>'+
      '<p class="why">'+m[2]+'</p>'+
      '<div class="stage"><div class="mframe"><section class="sl on">'+m[3]+
      '</section></div></div></div>';
  }).join(''));
  /* the counter and the clock run off the same 30 s loop the animation uses */
  const t0=performance.now();
  function tick(){
    const e=((performance.now()-t0)/1000)%30, k=e/30;
    document.querySelectorAll('.sfgn').forEach(function(n){
      const a=n.dataset.k.split(',');
      n.textContent=a[Math.min(a.length-1,Math.floor(k*a.length))];
    });
    document.querySelectorAll('.sfgt').forEach(function(n){
      const r=Math.max(0,Math.ceil(30-e));
      n.textContent='0:'+(r<10?'0':'')+r;
    });
    requestAnimationFrame(tick);
  }
  tick();
})();
function fitAll(){
  document.querySelectorAll('.stage').forEach(function(s){
    s.querySelector('.mframe').style.transform='scale('+(s.clientWidth/1920)+')';
  });
}
addEventListener('resize',fitAll); addEventListener('load',fitAll); fitAll();
</script>
</body>
</html>
"""

t = head + MOCKCSS + BODY + body + DESIGNS + TAIL
t = t.replace('<link rel="stylesheet" href="assets/fonts2/embed4.css">',
              "<style>\n" + (here/"assets/fonts2/embed4.css").read_text() + "\n</style>")
t = t.replace("__SFGPX__", (here/"assets/sfg_px.json").read_text())
PX = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
tbl = re.search(r"for key, path, mime in \[(.*?)\]:", (here/"tools/build.py").read_text(), re.S)
for key, path, mime in re.findall(r'\("(__\w+?__)","([^"]+)","([^"]+)"\)', tbl.group(1)):
    t = t.replace(key, PX)
for key, val in [("__S1__","assets/study1_deck.json"), ("__S2__","assets/study2_deck.json"),
                 ("__OVL__","assets/overlap.json"), ("__ARENA__","assets/arena.json"),
                 ("__SFGR__","assets/sfg_real.json")]:
    t = t.replace(key, (here/val).read_text())
t = t.replace("__EDA__", json.dumps({m["n"]: PX for m in
              json.loads((here/"assets/eda/index.json").read_text())}, separators=(",",":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",",":")))
assert "__" not in t.split("<script>")[-1][:200]
out = here/"mocks/Mocks_SFG.html"; out.write_text(t)
inner = t[t.index("<meta charset"):]
inner = inner.replace('<meta charset="utf-8">','',1)
inner = re.sub(r'<meta name="viewport"[^>]*>','',inner,count=1)
inner = re.sub(r'<title>.*?</title>','',inner,count=1,flags=re.S)
inner = inner.replace("</head>","",1).replace("<body>","",1)
inner = inner.replace("</body>","",1).replace("</html>","",1)
(here/"mocks/pub/sfg.html").write_text(inner.strip())
print(out.name, out.stat().st_size//1024, "KB")
