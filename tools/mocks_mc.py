"""Builds mocks/Mocks_MC.html: three composed versions of the manipulation-check
   slide, all drawn from Elay's own Spatial Foraging Game arena data."""
import base64, json, pathlib, re

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()
head   = src[:src.index("</head>")]
body   = src[src.index("<script>")+len("<script>"):
             src.index("/* ---------------- engine ---------------- */")]

DESIGNS = r"""
/* the two measures, drawn small */
function angGlyph(deg, col){
  const a=(deg*Math.PI)/180, R=50, c=col||'var(--c4)';
  return '<svg viewBox="0 0 72 72">'+
    '<path d="M8 60 H 66" stroke="currentColor" stroke-opacity=".32" stroke-width="5" '+
      'stroke-linecap="round" fill="none"/>'+
    '<path d="M8 60 L '+(8+R*Math.cos(a)).toFixed(1)+' '+(60-R*Math.sin(a)).toFixed(1)+
      '" stroke="'+c+'" stroke-width="6" stroke-linecap="round" fill="none"/>'+
    '<path d="M 32 60 A 24 24 0 0 0 '+(8+24*Math.cos(a)).toFixed(1)+' '+
      (60-24*Math.sin(a)).toFixed(1)+'" stroke="'+c+'" stroke-width="4" fill="none"/></svg>';
}
function dotGlyph(pct, col){
  const c=col||'var(--c4)'; let d='';
  for(let i=0;i<100;i++){
    const r=Math.floor(i/10), k=i%10;
    d+='<circle cx="'+(4+k*7.1)+'" cy="'+(4+r*7.1)+'" r="2.6" fill="'+
       (i<pct?c:'currentColor')+'"'+(i<pct?'':' opacity=".26"')+'/>';
  }
  return '<svg viewBox="0 0 72 72">'+d+'</svg>';
}
const MC=[['c','Clumpy',30,8],['d','Diffuse',19.7,12]];

/* one card: the condition name on top, a rule, the arena, a rule, the two
   numbers side by side. Nothing outside the card. */
function mcCard(m, dark){
  const k = dark ? 'dk' : 'lt';
  const gc = dark ? 'var(--c5)' : 'var(--c4)';
  return '<div class="mc '+k+'">'+
    '<div class="mch">'+m[1]+'</div>'+
    '<div class="mca">'+mcArena(m[0],560)+'</div>'+
    '<div class="mcf">'+
      '<div class="mcs">'+angGlyph(m[2],gc)+'<div><b>'+m[2]+'&deg;</b>'+
        '<span>turn after food</span></div></div>'+
      '<div class="mcs">'+dotGlyph(m[3],gc)+'<div><b>'+m[3]+'%</b>'+
        '<span>arena visited</span></div></div>'+
    '</div></div>';
}
function slide(dark){
  return cell({x:M,y:M,w:1792,h:952,size:'col',
    hl:'Study 1: Manipulation Check',
    body:'<div class="row2">'+MC.map(function(m){return mcCard(m,dark);}).join('')+'</div>'});
}

const MOCKS=[
 ['DARK','One dark card each',
  'The condition name sits at the top, centred, with a rule under it. Then the arena, then '+
  'a second rule and the two numbers side by side, split once down the middle. Everything '+
  'lives inside one object and nothing hangs off it. The arenas are not drawings any more: '+
  'each line is every position sample in one recorded Spatial Foraging Game session, and '+
  'each dot is a resource that participant actually collected.',
  slide(true)],
 ['LIGHT','The same card in white',
  'Identical structure on the deck\'s own white plate, with the arena still dark inside it. '+
  'Quieter next to the other bento slides, and the numbers read in ink rather than on glass.',
  slide(false)]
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

.row2{flex:1;min-height:0;display:flex;gap:96px;margin-top:20px;align-items:flex-start;
  justify-content:center}

.mc{flex:0 0 auto;width:566px;border-radius:30px;overflow:hidden}
.mc.lt{background:#FFFFFF;border:3px solid #DDE3E9;color:#111315}
.mc.dk{background:#0E1113;color:#FFFFFF}
.mch{text-align:center;font-size:38px;font-weight:600;letter-spacing:-.016em;
  padding:20px 20px 18px}
.mc.lt .mch{border-bottom:3px solid #E7ECF0}
.mc.dk .mch{border-bottom:2px solid rgba(255,255,255,.20)}
.mca{display:flex;justify-content:center;line-height:0}
.mca .arena{border-radius:0}
.mcf{display:flex}
.mc.lt .mcf{border-top:3px solid #E7ECF0}
.mc.dk .mcf{border-top:2px solid rgba(255,255,255,.20)}
.mcs{flex:1 1 0;min-width:0;display:flex;align-items:center;justify-content:center;gap:15px;
  padding:19px 16px}
.mc.lt .mcs+.mcs{border-left:3px solid #E7ECF0}
.mc.dk .mcs+.mcs{border-left:2px solid rgba(255,255,255,.20)}
.mcs svg{width:56px;height:56px;flex:0 0 auto}
.mcs b{display:block;font-size:40px;font-weight:700;line-height:1;letter-spacing:-.02em}
.mcs span{display:block;font-size:21px;margin-top:5px}
.mc.lt .mcs span{color:var(--mut)}
.mc.dk .mcs span{color:rgba(255,255,255,.70)}
</style>
"""

BODY = """
</head>
<body>
<div id="wrap">
  <div class="top">
    <h1>Manipulation check &middot; three composed versions</h1>
    <p>Live slides, not screenshots. Both use recorded sessions from your own Spatial
    Foraging Game, one participant per condition, from the logs of 29 December 2025.</p>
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
out = here/"mocks/Mocks_MC.html"
out.write_text(t)
print(out.name, out.stat().st_size//1024, "KB")
