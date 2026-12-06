"""Builds mocks/Mocks_Slide18.html: the manipulation-check slide as it stands,
   and a version drawn as graphics with the two spatial measures on it."""
import base64, json, pathlib, re

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()
head   = src[:src.index("</head>")]
body   = src[src.index("<script>")+len("<script>"):
             src.index("/* ---------------- engine ---------------- */")]

DESIGNS = r"""
/* the arena, drawn: a resource field of the right shape, and one walk over it */
function resField(mode){
  const r = rng(mode==='c' ? 7 : 11);
  let s='';
  if(mode==='c'){
    /* two patches, centred on the two places the walk settles */
    const L=C_FOOD.filter(function(p){return p[0]<441;});
    const R=C_FOOD.filter(function(p){return p[0]>=441;});
    [L,R].forEach(function(g){
      if(!g.length) return;
      const cx=g.reduce(function(a,p){return a+p[0];},0)/g.length;
      const cy=g.reduce(function(a,p){return a+p[1];},0)/g.length;
      for(let i=0;i<80;i++){
        const a=r()*Math.PI*2, d=Math.sqrt(r())*132;
        s+='<circle cx="'+(cx+Math.cos(a)*d).toFixed(0)+'" cy="'+(cy+Math.sin(a)*d).toFixed(0)+
           '" r="8" fill="var(--c3)"/>';
      }
    });
  } else {
    for(let i=0;i<430;i++)
      s+='<circle cx="'+(r()*856+14).toFixed(0)+'" cy="'+(r()*856+14).toFixed(0)+
         '" r="6" fill="var(--c3)"/>';
  }
  return s;
}
function arenaPanel(mode, size){
  const d = (mode==='c') ? C_D : D_D;
  return '<div class="arenabox" style="width:'+size+'px;height:'+size+'px">'+
    '<svg viewBox="0 0 883 884">'+ resField(mode)+
      '<path d="'+d+'" fill="none" stroke="#15181A" stroke-width="6" '+
      'stroke-linecap="round" stroke-linejoin="round"/></svg></div>';
}

/* the two measures, as light tiles under each arena */
function angGlyph(deg){
  const a=(deg*Math.PI)/180, R=52;
  return '<svg viewBox="0 0 76 76">'+
    '<path d="M8 64 H 68" stroke="#C3CBD3" stroke-width="5" stroke-linecap="round" fill="none"/>'+
    '<path d="M8 64 L '+(8+R*Math.cos(a)).toFixed(1)+' '+(64-R*Math.sin(a)).toFixed(1)+
      '" stroke="var(--c4)" stroke-width="6" stroke-linecap="round" fill="none"/>'+
    '<path d="M 34 64 A 26 26 0 0 0 '+(8+26*Math.cos(a)).toFixed(1)+' '+
      (64-26*Math.sin(a)).toFixed(1)+'" stroke="var(--c4)" stroke-width="4" fill="none"/>'+
    '</svg>';
}
function dotGlyph(pct){
  let d='';
  for(let i=0;i<100;i++){
    const rr=Math.floor(i/10), c=i%10;
    d+='<circle cx="'+(4.5+c*7.5)+'" cy="'+(4.5+rr*7.5)+'" r="2.7" fill="'+
       (i<pct?'var(--c4)':'#D7DEE4')+'"/>';
  }
  return '<svg viewBox="0 0 76 76">'+d+'</svg>';
}
function tile(glyph, big, label){
  return '<div class="mtile">'+glyph+'<div class="mt"><b>'+big+'</b><span>'+label+
    '</span></div></div>';
}
function mcCol(mode, title, deg, pct){
  return '<div class="mcol"><div class="hlb">'+title+'</div>'+
    arenaPanel(mode,516)+
    '<div class="mrow">'+
      tile(angGlyph(deg), deg+'&deg;', 'turn right after<br>finding food')+
      tile(dotGlyph(pct), pct+'%', 'of the arena<br>visited')+
    '</div></div>';
}
function newSlide(){
  return cell({x:M,y:M,w:1792,h:952,size:'col',
    hl:'Study 1: Manipulation Check',
    body:'<div class="mcwrap">'+ mcCol('c','Clumpy',30,8)+ mcCol('d','Diffuse',19.7,12)+
      '</div>'})+
    '<div class="pagefoot" style="top:1032px">Hills, Todd &amp; Goldstone (2008) '+
    '&nbsp;·&nbsp; the arenas and the walks are drawn, the two numbers are theirs, '+
    'and our manipulation check reproduces them</div>';
}

/* NOW · the published figure panels, as the slide carries them today */
function nowSlide(){
  return cell({x:M,y:M,w:1792,h:864,size:'col',
    hl:'Study 1: Manipulation Check',
    body:'<div class="mcp">'+
      '<div class="mcc"><div class="hlb">Clumpy</div>'+
        '<img class="fg mcimg" src="'+F_CLUMPY_P+'" alt=""></div>'+
      '<div class="mcc"><div class="hlb">Diffuse</div>'+
        '<img class="fg mcimg" src="'+F_DIFFUSE_P+'" alt=""></div>'+
      '</div>'})+
    '<div class="pagefoot" style="top:966px">Illustration, not our data: Hills, Todd &amp; '+
    'Goldstone (2008), Figure 1b</div>';
}

const MOCKS=[
 ['NOW','The slide as it stands',
  'Two scanned panels from the paper, with their own axes and tick labels, under a title '+
  'that says Study 1. It reads as a figure lifted from a journal, and the only thing it '+
  'claims is the shape of the two walks.',
  nowSlide()],
 ['NEW','Drawn, with both measures on it',
  'The arenas are drawn rather than scanned: the resources sit where they lie, clustered on '+
  'the left and spread on the right, and one walk runs over each. Under each arena the two '+
  'measures the original paper reports, the turn right after food is found and the share of '+
  'the arena covered. The slide now carries the manipulation check itself rather than a '+
  'picture of someone else\'s figure, and nothing on it needs a journal axis to be read.',
  newSlide()]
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
.mcwrap{flex:1;min-height:0;display:flex;gap:80px;margin-top:20px}
.mcol{flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;gap:14px}
.mcol .hlb{font-size:38px;font-weight:600;color:var(--ink)}
.arenabox{border-radius:26px;background:#FFFFFF;border:3px solid #C9D1D8;overflow:hidden;
  flex:0 0 auto}
.arenabox svg{width:100%;height:100%;display:block}
.mrow{display:flex;gap:24px;margin-top:4px;align-self:stretch}
.mtile{flex:1 1 0;min-width:0;display:flex;align-items:center;gap:18px;background:#FFFFFF;
  border:3px solid #D7DEE4;border-radius:22px;padding:18px 20px}
.mtile svg{width:76px;height:76px;flex:0 0 auto;display:block}
.mtile .mt{display:flex;flex-direction:column;gap:2px;min-width:0}
.mtile .mt b{font-size:50px;font-weight:700;line-height:1;letter-spacing:-.02em}
.mtile .mt span{font-size:23px;color:var(--mut);line-height:1.25}
</style>
"""

BODY = """
</head>
<body>
<div id="wrap">
  <div class="top">
    <h1>Manipulation check &middot; drawn instead of scanned</h1>
    <p>Live slides, not screenshots. Nothing in the deck has changed.</p>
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
PX = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
KEEP = {"__F_CLUMPY_P__", "__F_DIFFUSE_P__"}
tbl = re.search(r"for key, path, mime in \[(.*?)\]:", (here/"tools/build.py").read_text(), re.S)
for key, path, mime in re.findall(r'\("(__\w+?__)","([^"]+)","([^"]+)"\)', tbl.group(1)):
    if key in KEEP:
        t = t.replace(key, "data:%s;base64,%s" %
                      (mime, base64.b64encode((here/path).read_bytes()).decode()))
    else:
        t = t.replace(key, PX)
for key, val in [("__S1__","assets/study1_deck.json"), ("__S2__","assets/study2_deck.json"),
                 ("__OVL__","assets/overlap.json"), ("__ARENA__","assets/arena.json")]:
    t = t.replace(key, (here/val).read_text())
t = t.replace("__EDA__", json.dumps({m["n"]: PX for m in
              json.loads((here/"assets/eda/index.json").read_text())}, separators=(",",":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",",":")))
assert "__" not in t.split("<script>")[-1][:200]
out = here/"mocks/Mocks_Slide18.html"
out.write_text(t)
print(out.name, out.stat().st_size//1024, "KB")
