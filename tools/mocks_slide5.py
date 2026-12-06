"""Builds mocks/Mocks_Slide5.html: the clumpy-diffuse slide as it stands, and
   two ways to settle what the bar under each walk is actually claiming."""
import base64, json, pathlib, re

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()
head   = src[:src.index("</head>")]
body   = src[src.index("<script>")+len("<script>"):
             src.index("/* ---------------- engine ---------------- */")]

DESIGNS = r"""
/* the two walks, drawn the same way in every option */
function walkC(extra){
  return photoCell({x:M,y:M,w:883,h:884,shot:CANOPY_C,hl:'Clumpy',
    say:(arguments[1]||''),
    layer:groveLayer({x:0,y:0,w:883,h:884,d:C_D,food:C_FOOD,bs:118,mk:128,
      speed:180,dur:44})+(extra||'')});
}
function walkD(extra){
  return photoCell({x:M+883+G,y:M,w:883,h:884,shot:CANOPY_D,hl:'Diffuse',
    say:(arguments[1]||''),
    layer:groveLayer({x:0,y:0,w:883,h:884,d:D_D,food:D_FOOD,bs:62,one:true,mk:128,
      speed:205,dur:44})+(extra||'')});
}

/* NOW · the phase bar, hand marked. Drawn statically here from the same
   PHASES table the deck uses, so the mock shows the finished bar. */
function staticBar(walk){
  const P=PHASES[walk]; let s='<div class="pbar">';
  P.forEach(function(seg,i){
    const end=(i+1<P.length)?P[i+1][1]:1;
    s+='<div class="seg '+seg[0]+'" style="flex:0 0 '+((end-seg[1])*100).toFixed(2)+'%">'+
       (((end-seg[1])>0.11)?(seg[0]==='e'?'Explore':'Exploit'):'')+'</div>';
  });
  return s+'</div>';
}
function nowSlide(){
  return walkC(staticBar('clumpy'))+ walkD(staticBar('diffuse'))+
    '<div class="pleg"><span><i class="e"></i>Explore</span>'+
    '<span><i class="x"></i>Exploit</span></div>';
}

/* A · no bar at all. The walks carry the slide. */
function optA(){
  return walkC('', 'Works one tree, then the next.')+
         walkD('', 'Keeps moving, never settles.');
}

/* B · the bar stops claiming phases and reports the one number the
      original paper reports: how much of the arena the walk covered. */
function areaBar(pct, label){
  return '<div class="abar"><div class="afill" style="width:'+(pct*100/14).toFixed(1)+
    '%"><span>'+label+'</span></div></div>';
}
function optB(){
  return walkC(areaBar(8,'8%'))+ walkD(areaBar(12,'12%'))+
    '<div class="pleg"><span style="color:var(--mut);font-size:27px">'+
    'Share of the arena visited &nbsp;·&nbsp; Hills, Todd &amp; Goldstone (2008), '+
    'and reproduced in our manipulation check</span></div>';
}


/* ---- the two spatial measures, drawn as small badges on the photograph ----
   Each badge is a picture of a number from Hills, Todd & Goldstone (2008),
   not a measurement of the drawn walk. The caption says so. */
function dotBadge(pct){
  let d='';
  for(let i=0;i<100;i++){
    const r=Math.floor(i/10), c=i%10;
    d+='<circle cx="'+(13+c*22.2)+'" cy="'+(13+r*22.2)+'" r="8.2" fill="'+
       (i<pct?'var(--c3)':'rgba(255,255,255,.34)')+'"/>';
  }
  return '<div class="sbadge"><svg viewBox="0 0 226 226">'+d+'</svg>'+
    '<div class="sb"><b>'+pct+'%</b><span>of the arena<br>visited</span></div></div>';
}
function angBadge(deg){
  const R=150, a=(deg*Math.PI)/180;
  const x1=20+R, y1=200, x2=20+R*Math.cos(a), y2=200-R*Math.sin(a);
  return '<div class="sbadge"><svg viewBox="0 0 226 226">'+
    '<path d="M20 200 H '+x1+'" stroke="rgba(255,255,255,.42)" stroke-width="6" '+
      'stroke-linecap="round" fill="none"/>'+
    '<path d="M20 200 L '+x2.toFixed(1)+' '+y2.toFixed(1)+'" stroke="var(--c3)" '+
      'stroke-width="8" stroke-linecap="round" fill="none"/>'+
    '<path d="M 90 200 A 70 70 0 0 0 '+(20+70*Math.cos(a)).toFixed(1)+' '+
      (200-70*Math.sin(a)).toFixed(1)+'" stroke="var(--c3)" stroke-width="5" '+
      'fill="none"/></svg>'+
    '<div class="sb"><b>'+deg+'&deg;</b><span>turn right after<br>finding food</span></div></div>';
}
function optA1(){
  return walkC(dotBadge(8), 'Works one tree, then the next.')+
         walkD(dotBadge(12), 'Keeps moving, never settles.')+
         '<div class="pleg"><span style="color:var(--mut);font-size:27px">'+
         'Hills, Todd &amp; Goldstone (2008) &nbsp;·&nbsp; share of the arena each '+
         'group covered, and reproduced in our manipulation check</span></div>';
}
function optA2(){
  return walkC(angBadge(30), 'Works one tree, then the next.')+
         walkD(angBadge(19.7), 'Keeps moving, never settles.')+
         '<div class="pleg"><span style="color:var(--mut);font-size:27px">'+
         'Hills, Todd &amp; Goldstone (2008) &nbsp;·&nbsp; mean turning angle in the '+
         'moment after a resource is found</span></div>';
}
function optA3(){
  return walkC('<div class="sstack">'+angBadge(30)+dotBadge(8)+'</div>',
               'Works one tree, then the next.')+
         walkD('<div class="sstack">'+angBadge(19.7)+dotBadge(12)+'</div>',
               'Keeps moving, never settles.')+
         '<div class="pleg"><span style="color:var(--mut);font-size:27px">'+
         'Hills, Todd &amp; Goldstone (2008), both measures</span></div>';
}

const MOCKS=[
 ['NOW','The phase bar, as it is today',
  'Each walk carries a bar that fills as the monkey moves, coloured explore and exploit '+
  'from phases marked by hand. The bar reads as a measurement, and that is the problem: '+
  'it shows 43% exploitation for the diffuse walk where the manipulation check measured '+
  '14.7%, and neither pre-registration defines what a phase is in a spatial walk at all.',
  nowSlide()],
 ['A','No bar. The walks carry the slide',
  'The bar and the legend are gone. Two walks, two sentences, nothing to define. The slide '+
  'now says only what it can prove on sight, that the environment changes how you move, and '+
  'the words explore and exploit enter later, in the Creative Foraging Game and the Animals '+
  'Task, where your pre-registration actually defines them. Nothing to explain on stage and '+
  'nothing that can contradict a later number. This is what I recommend.',
  optA()],
 ['A1','A, plus the area covered',
  'The same slide as A, with one small badge on each photograph: a hundred dots, eight lit '+
  'on the left and twelve on the right. It is a picture of the number rather than a '+
  'measurement of the drawn walk, and the grey line underneath credits it. Nothing to '+
  'define: the audience sees that one of them covered more ground.',
  optA1()],
 ['A2','A, plus the turning angle',
  'The same slide as A, with the other measure drawn instead: the angle of the turn in the '+
  'moment right after food is found, thirty degrees on the left against nineteen point seven '+
  'on the right. A wedge is read instantly and needs no units explained. This is the measure '+
  'Hills leads with, and it says what the forager did rather than where it went.',
  optA2()],
 ['A3','A, with both measures',
  'Both badges stacked in the corner. Everything the literature reports about the spatial '+
  'walk, on one slide. The cost is that the corner is now busy and the photograph loses the '+
  'quiet that made A work.',
  optA3()],
 ['B','The bar reports area covered',
  'The bar stays, in the same place and the same shape, but it stops claiming phases. It now '+
  'shows the one spatial number Hills, Todd and Goldstone report and your manipulation check '+
  'reproduces: the share of the arena the walk covered, 8% clumpy against 12% diffuse. It is '+
  'a measurement rather than a definition, and the whole explanation is one sentence: this '+
  'one covered less ground. Weaker visually, because the two bars sit close together.',
  optB()]
];
"""

MOCKCSS = """
<style>
html,body{background:#EEF0F3;overflow:auto}
body{color:var(--ink)}
#wrap{max-width:1240px;margin:0 auto;padding:48px 24px 140px}
.top{padding-bottom:26px;border-bottom:1px solid #DDE1E6;margin-bottom:10px}
.top h1{font-size:clamp(28px,4vw,44px);font-weight:700;letter-spacing:-.03em;line-height:1.08}
.top p{color:var(--mut);font-size:17px;line-height:1.66;max-width:76ch;margin-top:14px}
.mock{margin:52px 0}
.mock .lab{display:flex;align-items:baseline;gap:13px;flex-wrap:wrap}
.mock .lab b{font-size:12.5px;font-weight:600;letter-spacing:.08em;background:var(--ink);
  color:#fff;padding:4px 11px;border-radius:4px}
.mock .lab h3{font-size:22px;font-weight:600;letter-spacing:-.02em}
.mock .why{color:var(--mut);font-size:16.5px;line-height:1.66;max-width:78ch;margin:10px 0 18px}
.stage{position:relative;width:100%;aspect-ratio:16/9;border-radius:10px;overflow:hidden;
  background:var(--page);box-shadow:0 2px 4px rgba(16,24,32,.06),0 16px 40px rgba(16,24,32,.12)}
.mframe{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;
  background:var(--page)}
.sl{transition:none}
/* option B's bar */
.abar{position:absolute;left:46px;right:46px;bottom:40px;height:84px;z-index:4;
  border-radius:18px;background:rgba(11,14,16,.74);overflow:hidden;
  outline:2px solid rgba(255,255,255,.62);outline-offset:-2px}
.afill{height:100%;background:var(--c3);display:flex;align-items:center;
  justify-content:flex-end;padding-right:16px;border-radius:18px 0 0 18px}
.afill span{font-size:30px;font-weight:700;color:#0E1113}
.atick{position:absolute;inset:0;display:flex;align-items:center;
  justify-content:space-between;padding:0 20px;pointer-events:none}
.atick span{font-size:22px;font-weight:600;color:rgba(255,255,255,.62)}
.atick span:first-child{opacity:0}
/* the measure badges */
.sbadge{position:absolute;left:46px;bottom:40px;z-index:4;display:flex;align-items:center;
  gap:26px;background:rgba(11,14,16,.80);border-radius:24px;padding:24px 34px 24px 26px;
  outline:2px solid rgba(255,255,255,.34);outline-offset:-2px}
.sbadge svg{width:152px;height:152px;display:block;flex:0 0 auto}
.sbadge .sb{display:flex;flex-direction:column;gap:6px}
.sbadge .sb b{font-size:62px;font-weight:700;color:#fff;line-height:1}
.sbadge .sb span{font-size:27px;color:rgba(255,255,255,.80);line-height:1.3}
.sstack{position:absolute;left:0;right:0;bottom:0;top:0}
.sstack .sbadge:nth-child(1){bottom:238px}
</style>
"""

BODY = """
</head>
<body>
<div id="wrap">
  <div class="top">
    <h1>Clumpy and diffuse &middot; what the bar should say</h1>
    <p>Live slides, not screenshots. Nothing in the deck has changed. The walks are shown
    complete here rather than drawing themselves, so the three can be compared side by side.</p>
  </div>
</div>
<script>
"""

TAIL = """
(function(){
  const w=document.getElementById('wrap');
  w.insertAdjacentHTML('beforeend', MOCKS.map(function(m){
    return '<div class="mock"><div class="lab"><b>'+m[0]+'</b><h3>'+m[1]+'</h3></div>'+
      '<p class="why">'+m[2]+'</p>'+
      '<div class="stage"><div class="mframe"><section class="sl on">'+m[3]+
      '</section></div></div></div>';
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
tbl = re.search(r"for key, path, mime in \[(.*?)\]:", (here/"tools/build.py").read_text(), re.S)
for key, path, mime in re.findall(r'\("(__\w+?__)","([^"]+)","([^"]+)"\)', tbl.group(1)):
    p = here/path
    t = t.replace(key, "data:%s;base64,%s" % (mime, base64.b64encode(p.read_bytes()).decode())
                  if key in ("__CANOPY_C__", "__CANOPY_D__")
                  else "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7")
for key, val in [("__S1__","assets/study1_deck.json"), ("__S2__","assets/study2_deck.json"),
                 ("__OVL__","assets/overlap.json"), ("__ARENA__","assets/arena.json")]:
    t = t.replace(key, (here/val).read_text())
t = t.replace("__EDA__", json.dumps({m["n"]: "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
              for m in json.loads((here/"assets/eda/index.json").read_text())}, separators=(",",":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",",":")))
assert "__" not in t.split("<script>")[-1][:200]
out = here/"mocks/Mocks_Slide5.html"
out.write_text(t)
print(out.name, out.stat().st_size//1024, "KB")
