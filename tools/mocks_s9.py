"""mocks/Mocks_S9.html: slide 9 now that slide 12 is three panels. Slide 9 is
   the question and slide 12 is the answer, so the two should share a frame.
   Three ways to do that, each trading continuity against how much of the
   before-and-after design it gives away before the room has done the task."""
import base64, json, pathlib, re

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()
head = src[:src.index("</head>")]
body = src[src.index("<script>")+len("<script>"):
           src.index("/* ---------------- engine ---------------- */")]

MOCKCSS = """
<style>
html,body{background:#0E1113;overflow:auto;height:auto}
#wrap{max-width:1360px;margin:0 auto;padding:56px 32px 120px}
.top h1{color:#fff;font-size:40px;font-weight:600;letter-spacing:-.02em}
.top p{color:#9AA3AC;font-size:19px;line-height:1.6;margin-top:14px;max-width:1040px}
.top p b{color:#F3DC45;font-weight:600}
.mock{margin-top:54px}
.lab{display:flex;align-items:baseline;gap:16px}
.lab b{color:#F3DC45;font-size:28px;font-weight:700}
.lab h3{color:#fff;font-size:28px;font-weight:600;letter-spacing:-.02em}
.lab.now b{color:#7D858E}
.why{color:#9AA3AC;font-size:18px;line-height:1.6;margin:10px 0 20px;max-width:1040px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.cap9{color:#7D858E;font-size:15px;letter-spacing:.09em;text-transform:uppercase;
  font-weight:700;margin:0 0 8px}
.stage{position:relative;width:100%;aspect-ratio:16/9;border-radius:16px;overflow:hidden;
  background:#fff;box-shadow:0 22px 58px rgba(0,0,0,.5)}
.mframe{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}
.mframe .sl{position:absolute;inset:0;opacity:1;visibility:visible;background:#fff}
.mframe .st{opacity:1}
.lsw{flex:1;min-height:0;display:flex}
.lsw svg.lset{width:100%;height:100%;min-height:0}
.role{font-size:24px;color:var(--mut);margin-top:12px;line-height:1.24}
/* the empty slot, and the question mark that can sit in it */
.qslot{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}
.qslot span{font-size:188px;font-weight:700;color:#D7DEE4;line-height:1}
.ghost{border-style:dashed!important}
</style>
"""

BODY = """
</head>
<body>
<div id="wrap">
<div class="top">
<h1>Slide 9, now that slide 12 is three panels</h1>
<p>Slide 9 asks the question and slide 12 answers it, with the thirty seconds of
animals in between. They should be <b>the same frame</b>: whatever slide 9 leaves
empty is what slide 12 fills. Today slide 9 still uses the old two-panel geometry,
so the answer arrives in a different shape than the question. Each option below
fixes that, and they differ in how much of the before-and-after design they give
away before the room has done the task.</p>
</div>
</div>
<script>
"""

DESIGNS = r"""
function frame(h){ return '<section class="sl on">'+h+'</section>'; }

/* the spatial panel in the slot slide 12 gives it */
function midSpatial(x,w,arena){
  return cell({x:x,y:108,w:w,h:864,size:'col s frm c3 pan',
    hl:'Spatial search',
    body:'<div class="hpair">'+
      '<div class="hcol"><div class="hlb">Diffuse</div>'+hillsArena('d',arena)+
        hillsTrace('d',arena)+'</div>'+
      '<div class="hcol"><div class="hlb">Clumpy</div>'+hillsArena('c',arena)+
        hillsTrace('c',arena)+'</div></div>'});
}
function arrowAt(x){ return '<div class="xarr" style="left:'+x+'px">'+arrowR()+'</div>'; }
function foot(){ return '<div class="pagefoot" style="top:1026px">'+CIT.s2008+'</div>'; }

/* as it is now: two panels, the old geometry */
const NOW = cell({x:M,y:M,w:1792,h:952})+
  midSpatial(108,790,300)+
  '<div class="xarr">'+arrowR()+'</div>'+
  cell({x:998,y:108,w:814,h:864,size:'col s frm c6 pan', hl:'Internal search'})+
  foot();

/* A: slide 12's frame exactly, both internal panels empty */
const A = cell({x:M,y:M,w:1792,h:952})+
  cell({x:108,y:108,w:452,h:864,size:'col s frm c6 pan',
    hl:'Internal search', body:'<div class="hlb">Before</div>'})+
  arrowAt(560)+ midSpatial(660,600,226)+ arrowAt(1260)+
  cell({x:1360,y:108,w:452,h:864,size:'col s frm c6 pan',
    hl:'Internal search', body:'<div class="hlb">After</div>'})+
  foot();

/* B: the same frame, but the empty slots carry a question mark */
const B = cell({x:M,y:M,w:1792,h:952})+
  cell({x:108,y:108,w:452,h:864,size:'col s frm c6 pan ghost',
    hl:'Internal search',
    body:'<div class="hlb">Before</div><div class="qslot"><span>?</span></div>'})+
  arrowAt(560)+ midSpatial(660,600,226)+ arrowAt(1260)+
  cell({x:1360,y:108,w:452,h:864,size:'col s frm c6 pan ghost',
    hl:'Internal search',
    body:'<div class="hlb">After</div><div class="qslot"><span>?</span></div>'})+
  foot();

/* C: the spatial panel already in its slide 12 slot, the Before slot left open */
const C = cell({x:M,y:M,w:1792,h:952})+
  midSpatial(660,600,226)+ arrowAt(1260)+
  cell({x:1360,y:108,w:452,h:864,size:'col s frm c6 pan',
    hl:'Internal search', body:'<div class="qslot"><span>?</span></div>'})+
  foot();

const MOCKS=[
 ['—','As it is now',
  'Two panels at 790 and 814, the geometry slide 12 used to have. The spatial arenas '+
  'are at their largest here, which is good, because this is the first time the room '+
  'sees them. But the answer on slide 12 now arrives in a different shape, so the '+
  'question and the answer do not visibly belong to each other.', NOW, true],
 ['A','Slide 12’s frame, both internal panels empty',
  'Slide 9 is slide 12 with the two side panels blank. The room sees the shape of the '+
  'design before it does the task, and slide 12 simply fills it in. The cleanest '+
  'question-and-answer pair, and the one I would take. It does give away that the '+
  'internal task ran twice, which is the point slide 12 is making.', A, false],
 ['B','The same frame, with a question mark in each empty panel',
  'Says out loud that the two panels are the open question, instead of leaving the room '+
  'to notice the blanks. Dashed borders mark them as not yet filled. Louder than A, and '+
  'it risks reading as a quiz rather than a setup.', B, false],
 ['C','Spatial already in its slot, only the After slot open',
  'Keeps the reveal. The spatial panel sits where it will sit on slide 12, one arrow '+
  'points to one open panel, and the Before panel does not exist yet. Slide 12 then '+
  'adds it on the left, and that addition is the point of slide 12. The left third of '+
  'slide 9 stays empty, which reads as deliberate at 16:9 but is the weakest frame.',
  C, false]
];
"""

TAIL = r"""
(function(){
  const w=document.getElementById('wrap');
  w.insertAdjacentHTML('beforeend', MOCKS.map(function(m){
    return '<div class="mock"><div class="lab'+(m[4]?' now':'')+'"><b>'+m[0]+'</b><h3>'+
      m[1]+'</h3></div><p class="why">'+m[2]+'</p>'+
      '<div class="stage"><div class="mframe">'+frame(m[3])+'</div></div></div>';
  }).join(''));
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
PX = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
KEEP = {"__HT_C__","__HT_D__"}
tbl = re.search(r"for key, path, mime in \[(.*?)\]:", (here/"tools/build.py").read_text(), re.S)
for key, path, mime in re.findall(r'\("(__\w+?__)","([^"]+)","([^"]+)"\)', tbl.group(1)):
    if key in KEEP:
        d = base64.b64encode((here/path).read_bytes()).decode()
        t = t.replace(key, "data:%s;base64,%s" % (mime, d))
    else:
        t = t.replace(key, PX)
for key, val in [("__S1__","assets/study1_deck.json"), ("__S2__","assets/study2_deck.json"),
                 ("__OVL__","assets/overlap.json"), ("__ARENA__","assets/arena.json"),
                 ("__SFGR__","assets/sfg_real.json"), ("__SFGX__","assets/sfg_x.json")]:
    t = t.replace(key, (here/val).read_text())
t = t.replace("__EDA__", json.dumps({m["n"]: PX for m in
              json.loads((here/"assets/eda/index.json").read_text())}, separators=(",",":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",",":")))
out = here/"mocks/Mocks_S9.html"; out.write_text(t)
inner = t[t.index("<meta charset"):]
inner = inner.replace('<meta charset="utf-8">','',1)
inner = re.sub(r'<meta name="viewport"[^>]*>','',inner,count=1)
inner = re.sub(r'<title>.*?</title>','',inner,count=1,flags=re.S)
inner = re.sub(r'<link rel="icon"[^>]*>','',inner,count=1)
inner = inner.replace("</head>","",1).replace("<body>","",1)
inner = inner.replace("</body>","",1).replace("</html>","",1)
(here/"mocks/pub/s9.html").write_text(inner.strip())
print(out.name, out.stat().st_size//1024, "KB")
