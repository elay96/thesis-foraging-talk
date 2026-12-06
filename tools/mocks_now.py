"""Builds mocks/Mocks_Study3.html: the Study 3 slide as it stands, and three
   simpler ways to draw the session. The deck's own CSS and helpers are reused."""
import base64, json, pathlib, re

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()
head   = src[:src.index("</head>")]
body   = src[src.index("<script>")+len("<script>"):
             src.index("/* ---------------- engine ---------------- */")]

DESIGNS = r"""
const TT={cfg:['Creative Foraging Game','var(--c5)','#13171A'],
          vft:['Animals Task','var(--c6)','#13171A'],
          wik:['Wikipedia Task','var(--c8)','#13171A'],
          fil:['Filler task','#E3E8EC','#6B737B']};

/* A · the same two rows, with every word that is not a task name removed */
function nowA(w){
  const ORD=[['cfg','wik','fil','vft'],['vft','wik','fil','cfg']];
  const GP=46, X0=58, BW=Math.round((w-X0-3*GP)/4), BH=132;
  let s='<svg viewBox="0 0 '+w+' 360">'+
    '<text x="'+w+'" y="28" text-anchor="end" font-size="27" fill="var(--mut)">'+
    'counterbalanced · 50 people per order</text>';
  ORD.forEach(function(row,r){
    const y=62+r*160;
    s+='<text x="0" y="'+(y+BH/2+11)+'" font-size="31" font-weight="600" '+
       'fill="var(--mut)">'+(r?'B':'A')+'</text>';
    row.forEach(function(k,i){
      const x=X0+i*(BW+GP);
      s+='<rect x="'+x+'" y="'+y+'" width="'+BW+'" height="'+BH+'" rx="30" fill="'+TT[k][1]+'"/>'+
         '<text x="'+(x+BW/2)+'" y="'+(y+BH/2+12)+'" text-anchor="middle" font-size="32" '+
         'font-weight="500" fill="'+TT[k][2]+'">'+TT[k][0]+'</text>';
    });
  });
  return s+'</svg>';
}

/* B · one row. The two slots that swap say so themselves. */
function nowB(w){
  const ROW=['cfg','wik','fil','vft'], ALT={0:'vft',3:'cfg'};
  const GP=46, X0=0, BW=Math.round((w-3*GP)/4), BH=150, Y=132;
  let s='<svg viewBox="0 0 '+w+' 330">';
  /* the swap, drawn over the two slots that take part in it */
  const x0=BW/2, x3=3*(BW+GP)+BW/2;
  s+='<path d="M '+x0+' '+(Y-18)+' C '+x0+' 20 '+x3+' 20 '+x3+' '+(Y-18)+
     '" fill="none" stroke="#39414A" stroke-width="4" stroke-dasharray="14 11"/>'+
     '<path d="M '+(x0-12)+' '+(Y-30)+' L '+x0+' '+(Y-8)+' L '+(x0+12)+' '+(Y-30)+
     ' Z" fill="#39414A"/>'+
     '<path d="M '+(x3-12)+' '+(Y-30)+' L '+x3+' '+(Y-8)+' L '+(x3+12)+' '+(Y-30)+
     ' Z" fill="#39414A"/>'+
     '<rect x="'+((x0+x3)/2-262)+'" y="18" width="524" height="52" rx="26" fill="var(--cell)"/>'+
     '<text x="'+((x0+x3)/2)+'" y="54" text-anchor="middle" font-size="29" '+
     'font-weight="600" fill="#111315">order swapped for half the sample</text>';
  ROW.forEach(function(k,i){
    const x=i*(BW+GP);
    s+='<rect x="'+x+'" y="'+Y+'" width="'+BW+'" height="'+BH+'" rx="32" fill="'+TT[k][1]+'"/>'+
       '<text x="'+(x+BW/2)+'" y="'+(Y+(ALT[i]?58:BH/2+11))+'" text-anchor="middle" '+
       'font-size="28" font-weight="500" fill="'+TT[k][2]+'">'+TT[k][0]+'</text>';
    if(ALT[i]) s+='<text x="'+(x+BW/2)+'" y="'+(Y+106)+'" text-anchor="middle" '+
       'font-size="26" fill="#13171A" opacity="0.58">or '+TT[ALT[i]][0]+'</text>';
  });
  return s+'</svg>';
}

/* C · the session read downwards, one step per line */
function nowC(w){
  const ROW=['cfg','wik','fil','vft'], ALT={0:'vft',3:'cfg'};
  const BW=Math.round(w*0.47), BH=108, GAP=26, X0=86;
  let s='<svg viewBox="0 0 '+w+' '+(4*(BH+GAP)+28)+'">';
  ROW.forEach(function(k,i){
    const y=i*(BH+GAP);
    s+='<text x="0" y="'+(y+BH/2+14)+'" font-size="40" font-weight="700" '+
       'fill="#C3CBD3">'+(i+1)+'</text>'+
       '<rect x="'+X0+'" y="'+y+'" width="'+BW+'" height="'+BH+'" rx="28" fill="'+TT[k][1]+'"/>'+
       '<text x="'+(X0+34)+'" y="'+(y+BH/2+12)+'" font-size="33" font-weight="500" '+
       'fill="'+TT[k][2]+'">'+TT[k][0]+'</text>';
    if(ALT[i]) s+='<text x="'+(X0+BW+34)+'" y="'+(y+BH/2+11)+'" font-size="29" '+
       'fill="var(--mut)">or '+TT[ALT[i]][0]+'</text>';
  });
  s+='<text x="'+X0+'" y="'+(4*(BH+GAP)+8)+'" font-size="27" fill="var(--mut)">'+
     'steps 1 and 4 are counterbalanced \u00b7 50 people per order</text>';
  return s+'</svg>';
}

const FOOT='<div class="pagefoot" style="top:966px">100 participants &nbsp;·&nbsp; '+
  'with Peter Todd &nbsp;·&nbsp; three one-sided Spearman correlations, '+
  'Benjamini-Hochberg at q = .05</div>';
function study3(vis){
  return cell({x:M,y:M,w:1792,h:884,
    hl:'Study 3: Ongoing',
    say:'Examining whether stable individual differences underlie search in '+
      'different domains.',
    vis:vis})+FOOT;
}

const MOCKS=[
 ['NOW','What is on the slide today',
  'A headline, a subtitle, a title line, a note on the right, two rows of four with '+
  'arrows, a rule and two sentences of prose. Nine things asking to be read.',
  study3(sessionDesign(1688))],
 ['A','The same two rows, stripped',
  'Nothing changed but what was removed: the arrows, the rule and both sentences of '+
  'prose are gone, and the boxes grew. The one fact the prose carried, that the order '+
  'is counterbalanced and fifty people take each, sits in a single grey line. Closest '+
  'to what you already have, so nothing has to be relearned.',
  study3(nowA(1688))],
 ['B','One row, and the swap drawn',
  'Half the ink. One session is one row, and the only thing that varies, which of the '+
  'two mental search tasks opens and which closes, is drawn as the swap it is. The two '+
  'slots that take part say "or" under their own name, so the dashed arc needs no '+
  'explaining.',
  study3(nowB(1688))],
 ['C','The session read downwards',
  'Four numbered steps, one per line, the way a protocol is actually written. It uses '+
  'the left half of the slide and leaves the right half empty, which is what makes it '+
  'feel calm. The counterbalancing rides along as a grey note on the two steps it '+
  'applies to.',
  study3(nowC(1688))]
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
</style>
"""

BODY = """
</head>
<body>
<div id="wrap">
  <div class="top">
    <h1>Study 3 &middot; three simpler layouts</h1>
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
tbl = re.search(r"for key, path, mime in \[(.*?)\]:", (here/"tools/build.py").read_text(), re.S)
for key, path, mime in re.findall(r'\("(__\w+?__)","([^"]+)","([^"]+)"\)', tbl.group(1)):
    t = t.replace(key, PX)
for key, val in [("__S1__","assets/study1_deck.json"), ("__S2__","assets/study2_deck.json"),
                 ("__OVL__","assets/overlap.json"), ("__ARENA__","assets/arena.json")]:
    t = t.replace(key, (here/val).read_text())
t = t.replace("__EDA__", json.dumps({m["n"]: PX for m in
              json.loads((here/"assets/eda/index.json").read_text())}, separators=(",",":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",",":")))
assert "__" not in t.split("<script>")[-1][:200]
out = here/"mocks/Mocks_Study3.html"
out.write_text(t)
print(out.name, out.stat().st_size//1024, "KB")
