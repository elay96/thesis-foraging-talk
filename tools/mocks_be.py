"""Builds mocks/Mocks_BE.html: three versions of the closing slide that ties the
   thesis to behavioural economics, through the supermarket."""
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
.mock{margin-top:62px}
.lab{display:flex;align-items:baseline;gap:18px}
.lab b{color:#F3DC45;font-size:30px;font-weight:700}
.lab h3{color:#fff;font-size:30px;font-weight:600;letter-spacing:-.02em}
.why{color:#9AA3AC;font-size:19px;line-height:1.6;margin:12px 0 22px;max-width:1040px}
.stage{position:relative;width:100%;aspect-ratio:16/9;border-radius:18px;overflow:hidden;
  background:#fff;box-shadow:0 26px 70px rgba(0,0,0,.5)}
.mframe{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}
.mframe .sl{position:absolute;inset:0;opacity:1;visibility:visible;background:#fff}

/* --- the store, drawn --- */
.spm{flex:1;min-height:0;margin-top:20px}
.spm svg{width:100%;height:100%;display:block}
.beq{display:flex;gap:26px;margin-top:30px}
.beq .q{flex:1;background:#FFFFFF;border:3px solid #E3E8EC;border-radius:28px;padding:34px 38px}
.beq .q.on{background:#111315;border-color:#111315}
.beq .ql{font-size:25px;font-weight:600;color:var(--mut);letter-spacing:.02em;
  text-transform:uppercase}
.beq .q.on .ql{color:#F3DC45}
.beq .qt{font-size:42px;font-weight:600;letter-spacing:-.02em;margin-top:12px;line-height:1.18}
.beq .q.on .qt{color:#fff}
.bel{font-size:36px;font-weight:500;color:var(--say);margin-top:24px}
.bel b{font-weight:700;color:var(--ink)}

/* --- three frames --- */
.bef{flex:1;display:flex;gap:26px;min-height:0;margin-top:20px}
.bef .fr{flex:1;display:flex;flex-direction:column;min-width:0}
.bef .fw{flex:1;border-radius:26px;overflow:hidden;position:relative;min-height:0;
  border:3px dashed #C9D2DA;display:flex;align-items:center;justify-content:center;
  background:#F9FAFB}
.bef .fw.art{border-style:solid;border-color:#E3E8EC}
.bef .ph{color:#9AA3AC;font-size:23px;text-align:center;padding:0 26px;line-height:1.5}
.bef .cap{font-size:32px;font-weight:600;margin-top:18px;letter-spacing:-.01em}
.bef .sub{font-size:25px;color:var(--mut);margin-top:6px}
.bemap{display:flex;gap:26px;margin-top:26px}
.bemap .mp{flex:1;border-radius:999px;padding:18px 0;text-align:center;font-size:30px;
  font-weight:600;color:#13171A}
.photoslot{position:relative;border-radius:30px;border:3px dashed #C9D2DA;background:#F9FAFB;
  display:flex;align-items:center;justify-content:center;text-align:center;color:#9AA3AC;
  font-size:24px;line-height:1.5;padding:30px}
</style>
"""

DESIGNS = r"""
/* ------------------------------------------------------------------
   the supermarket floor, drawn in the deck's own two-phase colours:
   the long weave between the shelves is exploration, the knot at the
   cheese counter is exploitation.
   ------------------------------------------------------------------ */
function storePlan(w){
  /* a serpentine down the aisles, then a knot at the counter: the same two
     phases, the same two colours, in a shop */
  function roundPath(p,r){
    let d='M '+p[0][0]+' '+p[0][1];
    for(let i=1;i<p.length-1;i++){
      const a=p[i-1], b=p[i], c=p[i+1];
      const v1=[b[0]-a[0],b[1]-a[1]], v2=[c[0]-b[0],c[1]-b[1]];
      const l1=Math.hypot(v1[0],v1[1])||1, l2=Math.hypot(v2[0],v2[1])||1;
      const r1=Math.min(r,l1/2), r2=Math.min(r,l2/2);
      d+=' L '+(b[0]-v1[0]/l1*r1).toFixed(1)+' '+(b[1]-v1[1]/l1*r1).toFixed(1)+
         ' Q '+b[0]+' '+b[1]+' '+(b[0]+v2[0]/l2*r2).toFixed(1)+' '+
         (b[1]+v2[1]/l2*r2).toFixed(1);
    }
    const e=p[p.length-1];
    return d+' L '+e[0]+' '+e[1];
  }
  const H=470, SH=[170,380,590,800], SW=96, SY=96, SHh=268;
  let s='<svg viewBox="0 0 1600 '+H+'" preserveAspectRatio="xMidYMid meet">'+
    '<rect x="2" y="2" width="1596" height="'+(H-4)+'" rx="26" fill="#FFFFFF" '+
      'stroke="#E3E8EC" stroke-width="3"/>';
  SH.forEach(function(x){
    s+='<rect x="'+x+'" y="'+SY+'" width="'+SW+'" height="'+SHh+'" rx="12" fill="#E7ECF0"/>';
  });
  /* the counter the manipulation is aimed at */
  s+='<rect x="1140" y="116" width="306" height="232" rx="26" fill="var(--c5)"/>'+
     '<text x="1293" y="170" text-anchor="middle" font-size="33" font-weight="600" '+
       'fill="#13171A">Cheese</text>';
  /* exploration: in one aisle, out the next */
  const EX=[[14,236],[112,236],[112,56],[290,56],[290,410],[500,410],[500,56],
            [710,56],[710,410],[920,410],[920,236],[1086,236]];
  s+='<path d="'+roundPath(EX,32)+'" fill="none" stroke="var(--exd)" stroke-width="9" '+
     'stroke-linecap="round" stroke-linejoin="round"/>';
  /* exploitation: the knot at the counter */
  s+='<path d="M 1086 236 C 1160 236 1200 186 1258 194 C 1322 203 1342 272 1288 300 '+
     'C 1234 328 1182 282 1210 240 C 1238 200 1308 214 1316 258 C 1324 294 1276 320 '+
     '1240 304" fill="none" stroke="#D98B1E" stroke-width="9" stroke-linecap="round" '+
     'stroke-linejoin="round"/>'+
     '<circle cx="14" cy="236" r="13" fill="var(--exd)"/>'+
     '<text x="14" y="292" font-size="26" fill="var(--mut)">you walk in</text>';
  /* the manipulation itself */
  s+='<rect x="1114" y="14" width="358" height="66" rx="33" fill="#111315"/>'+
     '<text x="1154" y="57" font-size="32" fill="#F3DC45">♪</text>'+
     '<text x="1186" y="56" font-size="29" font-weight="600" fill="#FFFFFF">'+
       'French music</text>'+
     '<path d="M 1293 84 L 1293 112" stroke="#111315" stroke-width="5" '+
       'stroke-linecap="round"/>';
  /* what each colour is, said once */
  s+='<g font-size="25" font-weight="600">'+
     '<rect x="14" y="434" width="22" height="22" rx="6" fill="var(--exd)"/>'+
     '<text x="48" y="453" fill="var(--say)">exploring the aisles</text>'+
     '<rect x="1140" y="434" width="22" height="22" rx="6" fill="#D98B1E"/>'+
     '<text x="1174" y="453" fill="var(--say)">working one counter</text></g>';
  return s+'</svg>';
}

function twoQ(on){
  return '<div class="beq">'+
    '<div class="q'+(on===0?' on':'')+'"><div class="ql">Behavioral economics</div>'+
      '<div class="qt">Was the choice rational?</div></div>'+
    '<div class="q'+(on===1?' on':'')+'"><div class="ql">Cognitive science</div>'+
      '<div class="qt">What search produced it?</div></div></div>';
}

const BEHL='How this connects to behavioral economics';

const MOCKS=[

['A','The aisle is an arena',
 'The same picture the talk has been using for thirty minutes, moved into a shop. '+
 'A blue weave between the shelves is exploration; the amber knot at the cheese '+
 'counter is exploitation; the black pill is the manipulation. No new vocabulary, '+
 'and no photograph to find.',
 cell({x:M,y:M,w:1792,h:952,size:'col',
   hl:BEHL,
   say:'The shop plays French music in the cheese aisle. It changed the environment '+
     'so that you would search it differently.',
   body:'<div class="spm">'+storePlan(1688)+'</div>'+
     '<div class="bel">Clumpy and diffuse are the same move, run in a lab.</div>'})],

['B','Two questions, one shopper',
 'The slide is the distinction itself. One photograph in the middle, and the two '+
 'disciplines as two cards: behavioural economics judges the choice, cognitive '+
 'science asks what produced it. The right-hand card is black, so the room can see '+
 'which one is yours without being told.',
 cell({x:M,y:M,w:1792,h:952,size:'col',
   hl:BEHL,
   say:'French music in the cheese aisle, and the basket comes out different.',
   body:'<div class="photoslot" style="flex:1;min-height:0;margin-top:18px">'+
     'AI image goes here<br>a supermarket cheese aisle from above, one shopper, '+
     'a small speaker on the shelf</div>'+
     twoQ(1)})],

['C','The manipulation, in three frames',
 'The mechanism, drawn left to right, and then the same three frames named in the '+
 'words the thesis uses. This is the version that makes the argument rather than '+
 'stating it: the audience reads environment, search, choice, and recognises the '+
 'design of your own experiment.',
 cell({x:M,y:M,w:1792,h:952,size:'col',
   hl:BEHL,
   body:'<div class="bef">'+
     '<div class="fr"><div class="fw"><div class="ph">AI image 1<br>'+
       'a shopper entering a supermarket, from above</div></div>'+
       '<div class="cap">You walk in</div>'+
       '<div class="sub">nothing has happened yet</div></div>'+
     '<div class="fr"><div class="fw"><div class="ph">AI image 2<br>'+
       'the cheese aisle, a small ceiling speaker, warm light</div></div>'+
       '<div class="cap">French music starts</div>'+
       '<div class="sub">the shop changed the environment</div></div>'+
     '<div class="fr"><div class="fw"><div class="ph">AI image 3<br>'+
       'a basket with French cheese in it</div></div>'+
       '<div class="cap">The basket changes</div>'+
       '<div class="sub">and you never noticed why</div></div>'+
     '</div>'+
     '<div class="bemap">'+
       '<div class="mp" style="background:var(--c3)">Environment</div>'+
       '<div class="mp" style="background:var(--c8)">Search process</div>'+
       '<div class="mp" style="background:var(--c2)">Choice</div></div>'+
     '<div class="bel">Behavioral economics asks if the choice was rational. '+
       '<b>We ask what search produced it.</b></div>'})]
];
"""

BODY = """
</head>
<body>
<div id="wrap">
  <div class="top">
    <h1>How this connects to behavioral economics &middot; three versions</h1>
    <p>Live slides, not screenshots, in the deck's own type and colour. They sit after
    Study 4 and before the thank-you. Dashed boxes are where the AI image drops in; the
    prompt for it is in the chat.</p>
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
out = here/"mocks/Mocks_BE.html"
out.write_text(t)

# the publishable copy: no doctype, html, head or body wrapper
inner = t
inner = inner[inner.index("<meta charset"):]
inner = inner.replace('<meta charset="utf-8">','',1)
inner = re.sub(r'<meta name="viewport"[^>]*>','',inner,count=1)
inner = re.sub(r'<title>.*?</title>','',inner,count=1,flags=re.S)
inner = inner.replace("</head>","",1).replace("<body>","",1)
inner = inner.replace("</body>","",1).replace("</html>","",1)
pub = here/"mocks/pub/be.html"
pub.write_text(inner.strip())
print(out.name, out.stat().st_size//1024, "KB  |", pub.name, pub.stat().st_size//1024, "KB")
