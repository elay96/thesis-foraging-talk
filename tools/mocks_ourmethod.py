"""Builds mocks/Mocks_OurMethod.html: three ways to draw the 'Our Method'
   slide that goes before the session picture in Study 2. The deck's own CSS
   and helpers are reused, so these are live slides and not screenshots."""
import base64, json, pathlib, re

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()
head   = src[:src.index("</head>")]
body   = src[src.index("<script>")+len("<script>"):
             src.index("/* ---------------- engine ---------------- */")]

DESIGNS = r"""
const INK='#111315', MUT='var(--mut)', LINE='#D7DEE4';
const C_X='var(--xp)', C_E='var(--ex)', C_ED='var(--exd)';

function om(vis, sub){
  return cell({x:M,y:M,w:1792,h:952,size:'col',
    hl:'Study 2: Wikipedia Task<span class="hlsub">Our Method</span>',
    body:(sub?'<div class="say" style="margin-top:16px">'+sub+'</div>':'')+
      '<div class="vis" style="flex:1;min-height:0;display:flex;align-items:center">'+
      vis+'</div>'});
}

/* ---------- A · the three signals, with the rules they actually use ---------- */
/* every icon is drawn in a 48 by 48 box and then placed, so the weights match */
function ico(cx, cy, r, body){
  const k = (r*2)/48;
  return '<g transform="translate('+(cx-r).toFixed(1)+' '+(cy-r).toFixed(1)+') scale('+
    k.toFixed(4)+')" fill="none" stroke="'+INK+'" stroke-width="3.6" '+
    'stroke-linecap="round" stroke-linejoin="round">'+body+'</g>';
}
/* a stopwatch: how long the visit lasted */
function icoClock(cx,cy,r){
  return ico(cx,cy,r,
    '<circle cx="24" cy="27" r="16"/>'+
    '<path d="M19 6h10"/><path d="M24 6v5"/>'+
    '<path d="M24 18v9h7"/>');
}
/* two patches and a jump between them: the topic moved */
function icoTopic(cx,cy,r){
  return ico(cx,cy,r,
    '<circle cx="10" cy="39" r="6" fill="'+INK+'" stroke="none"/>'+
    '<circle cx="38" cy="39" r="6"/>'+
    '<path d="M10 31C12 8 36 8 38 25"/>'+
    '<path d="M33.5 23 42.5 23 38 32Z" fill="'+INK+'" stroke="none"/>');
}
/* a pencil: the participant was writing */
function icoPen(cx,cy,r){
  return ico(cx,cy,r,
    '<g transform="rotate(38 24 24)">'+
      '<path d="M18 9h12v22l-6 9-6-9z"/>'+
      '<path d="M18 16h12"/><path d="M24 31v6"/>'+
    '</g>');
}

const SIGS=[
  ['Change of topic',  icoTopic, 'xeexxxeexxxxeexx',
   'same dominant topic', 'the topic changes'],
  ['Time on the page', icoClock, 'xxeexxxxeexxxeex',
   'more than 60 s', '60 s or less'],
  ['Writing',          icoPen,   'xxxeexxxeeexxxxe',
   'typed or pasted', 'only read']
];

function omA(w){
  const CW=536, GP=(w-3*CW)/2, CH=426, H=716;
  function strip(x,y,bw,seq){
    const n=seq.length, g=5, b=(bw-(n-1)*g)/n;
    let s='';
    for(let i=0;i<n;i++)
      s+='<rect x="'+(x+i*(b+g)).toFixed(1)+'" y="'+y+'" width="'+b.toFixed(1)+
         '" height="42" rx="7" fill="'+(seq[i]==='x'?C_X:C_E)+'"/>';
    return s;
  }
  let s='<svg viewBox="0 0 '+w+' '+H+'">';
  SIGS.forEach(function(g,i){
    const x=i*(CW+GP);
    s+='<rect x="'+x+'" y="0" width="'+CW+'" height="'+CH+'" rx="30" fill="#FFFFFF" '+
       'stroke="'+LINE+'" stroke-width="3"/>'+
       /* the number of the measure */
       '<circle cx="'+(x+46)+'" cy="86" r="25" fill="'+INK+'"/>'+
       '<text x="'+(x+46)+'" y="97" text-anchor="middle" font-size="30" '+
       'font-weight="600" fill="#FFFFFF">'+(i+1)+'</text>'+
       '<circle cx="'+(x+136)+'" cy="86" r="40" fill="#EEF2F6"/>'+
       g[1](x+136,86,22)+
       '<text x="'+(x+196)+'" y="99" font-size="36" font-weight="600" fill="'+INK+'">'+
       g[0]+'</text>'+
       '<circle cx="'+(x+48)+'" cy="183" r="11" fill="'+C_X+'"/>'+
       '<text x="'+(x+74)+'" y="193" font-size="26" fill="#39414A">Exploitation: '+g[3]+
       '</text>'+
       '<circle cx="'+(x+48)+'" cy="239" r="11" fill="'+C_E+'"/>'+
       '<text x="'+(x+74)+'" y="249" font-size="26" fill="#39414A">Exploration: '+g[4]+
       '</text>'+
       strip(x+40,302,CW-80,g[2])+
       '<text x="'+(x+40)+'" y="386" font-size="26" fill="'+MUT+'">its own switch count '+
       'for the session</text>';
    const mx=x+CW/2;
    s+='<path d="M '+mx+' '+(CH+6)+' V '+(CH+46)+' H '+(w/2)+' V '+(CH+92)+
       '" fill="none" stroke="#9AA3AC" stroke-width="4"/>';
  });
  s+='<path d="M '+(w/2-13)+' '+(CH+86)+' L '+(w/2)+' '+(CH+110)+' L '+(w/2+13)+' '+
     (CH+86)+'Z" fill="#9AA3AC"/>'+
     '<rect x="'+(w/2-370)+'" y="'+(CH+118)+'" width="740" height="96" rx="48" fill="'+INK+
     '"/>'+
     '<circle cx="'+(w/2-318)+'" cy="'+(CH+166)+'" r="25" fill="#3A434C"/>'+
     '<text x="'+(w/2-318)+'" y="'+(CH+177)+'" text-anchor="middle" font-size="30" '+
     'font-weight="600" fill="#FFFFFF">4</text>'+
     '<text x="'+(w/2+28)+'" y="'+(CH+178)+'" text-anchor="middle" font-size="36" '+
     'font-weight="600" fill="#FFFFFF">Composite switching score, PC1</text>'+
     '<text x="0" y="'+(H-8)+'" font-size="26" fill="'+MUT+'">Measures 1 to 3 each give '+
     'their own switch count &nbsp;·&nbsp; the three go into a PCA, and PC1 is '+
     'measure 4, the pre-registered one</text>';
  return s+'</svg>';
}

/* ---------- B · one signal against three, on the same session ---------- */
const SEQ1='xxxxxeeeexxxxxxxxxeeeeexx';
const SEQ3='xxxxeeeexxxxeexxxxeeeexxx';
function omB(w){
  const N=SEQ1.length, GAP=7, BW=(w-(N-1)*GAP)/N, BH=104, H=560;
  function strip(y,seq,other){
    let s='';
    for(let i=0;i<N;i++){
      const x=i*(BW+GAP);
      s+='<rect x="'+x.toFixed(1)+'" y="'+y+'" width="'+BW.toFixed(1)+'" height="'+BH+
         '" rx="12" fill="'+(seq[i]==='x'?C_X:C_E)+'"/>';
      if(other && seq[i]!==other[i])
        s+='<circle cx="'+(x+BW/2).toFixed(1)+'" cy="'+(y+BH+32)+'" r="9" fill="'+INK+'"/>';
    }
    let sw=0; for(let i=1;i<N;i++) if(seq[i]!==seq[i-1]) sw++;
    return [s,sw];
  }
  const a=strip(96,SEQ1), b=strip(330,SEQ3,SEQ1);
  let s='<svg viewBox="0 0 '+w+' '+H+'">'+
    '<text x="0" y="62" font-size="34" font-weight="600" fill="'+MUT+'">One signal alone: '+
      'time on the page, 60 s</text>'+
    '<text x="'+w+'" y="62" text-anchor="end" font-size="34" font-weight="600" fill="'+MUT+
      '" font-variant-numeric="tabular-nums">'+a[1]+' switches</text>'+ a[0] +
    '<text x="0" y="296" font-size="34" font-weight="600" fill="'+INK+'">All three: time, '+
      'topic and writing</text>'+
    '<text x="'+w+'" y="296" text-anchor="end" font-size="34" font-weight="600" fill="'+INK+
      '" font-variant-numeric="tabular-nums">'+b[1]+' switches</text>'+ b[0] +
    '<text x="0" y="'+(H-16)+'" font-size="29" fill="'+MUT+'">Each block is one page visit '+
      '&nbsp;·&nbsp; a dot marks a visit the two readings label differently '+
      '&nbsp;·&nbsp; schematic</text>';
  return s+'</svg>';
}

/* ---------- C · the three numbers, one card each ---------- */
function omC(w){
  const CW=Math.round((w-2*34)/3), H=560;
  const SEQ='xxxeeexxxxxeexxxx';
  function mini(x,y,bw,mode){
    const N=SEQ.length, g=5, b=(bw-(N-1)*g)/N;
    let s='';
    for(let i=0;i<N;i++)
      s+='<rect x="'+(x+i*(b+g)).toFixed(1)+'" y="'+y+'" width="'+b.toFixed(1)+
         '" height="54" rx="7" fill="'+(SEQ[i]==='x'?C_X:C_E)+'"/>';
    if(mode==='e'){  /* bracket the explore run */
      const i0=3,i1=5, x0=x+i0*(b+g), x1=x+i1*(b+g)+b;
      s+='<path d="M '+x0+' '+(y+74)+' v 16 H '+x1+' v -16" fill="none" stroke="'+INK+
         '" stroke-width="4"/>';
    } else if(mode==='x'){
      const i0=6,i1=10, x0=x+i0*(b+g), x1=x+i1*(b+g)+b;
      s+='<path d="M '+x0+' '+(y+74)+' v 16 H '+x1+' v -16" fill="none" stroke="'+INK+
         '" stroke-width="4"/>';
    } else {
      for(let i=1;i<N;i++) if(SEQ[i]!==SEQ[i-1])
        s+='<path d="M '+(x+i*(b+g)-g/2).toFixed(1)+' '+(y-14)+' v 82" stroke="'+INK+
           '" stroke-width="5" stroke-linecap="round"/>';
    }
    return s;
  }
  const CARD=[['Tendency to explore','median length of an explore phase','seconds','e'],
              ['Tendency to exploit','median length of an exploit phase','seconds','x'],
              ['Tendency to switch','transitions ÷ (page visits − 1)',
               'a rate between 0 and 1','s']];
  let s='<svg viewBox="0 0 '+w+' '+H+'">';
  CARD.forEach(function(c,i){
    const x=i*(CW+34);
    s+='<rect x="'+x+'" y="26" width="'+CW+'" height="470" rx="30" fill="#FFFFFF" '+
       'stroke="'+LINE+'" stroke-width="3"/>'+
       '<text x="'+(x+40)+'" y="106" font-size="40" font-weight="600" fill="'+INK+'">'+
       c[0]+'</text>'+
       mini(x+40, 190, CW-80, c[3])+
       '<text x="'+(x+40)+'" y="366" font-size="27" fill="#39414A">'+c[1]+'</text>'+
       '<text x="'+(x+40)+'" y="414" font-size="27" fill="'+MUT+'">'+c[2]+'</text>';
  });
  s+='<text x="0" y="'+(H-10)+'" font-size="29" fill="'+MUT+'">The same three numbers are '+
     'computed in every task in this talk.</text>';
  return s+'</svg>';
}

const MOCKS=[
 ['A','Three signals, three readings, one score',
  'The mechanism with the actual cut-offs on it. One card per signal, each with its icon, '+
  'the rule it applies and which side of the rule counts as exploitation: twenty seconds on '+
  'more than sixty seconds on the page, the dominant LDA topic staying the same, and any typing '+
  'or pasting during the visit. Each card carries its own strip, because each signal reads the '+
  'same session on its own and gives its own switch count, and the three counts go into a PCA '+
  'whose first component is the pre-registered dependent variable. Every number on this slide '+
  'is taken from AsPredicted #284638, not from the exploratory analysis.',
  om(omA(1688))],
 ['B','One signal against three',
  'The argument, drawn. The same session read twice: once on time alone, once on all three '+
  'signals, with a dot under every page visit where the two readings disagree. It makes the '+
  'point that a thinner method would have told you a different story, and it does it without '+
  'a word of prose. The strips here are a schematic, not a real participant.',
  om(omB(1688))],
 ['C','The three numbers',
  'The pre-registration, drawn. One card per dependent variable: how long an explore phase '+
  'is, how long an exploit phase is, and how often the two alternate. The small strip in each '+
  'card shows exactly which part of a session that number is measuring. This is the one that '+
  'carries furthest, because these same three numbers are what every other task in the talk '+
  'reports.',
  om(omC(1688))]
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
    <h1>Study 2 &middot; Our Method, three ways</h1>
    <p>Live slides, not screenshots. Nothing in the deck has changed. Each one would sit
    between the Kedrick paradigm slide and the picture of the two sessions.</p>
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
out = here/"mocks/Mocks_OurMethod.html"
out.write_text(t)
print(out.name, out.stat().st_size//1024, "KB")
