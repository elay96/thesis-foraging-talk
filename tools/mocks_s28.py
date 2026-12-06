"""Builds mocks/Mocks_S28.html: three designs for the four-measures slide, and
   three ways of giving the talk a navigation spine."""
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
h2.grp{color:#fff;font-size:30px;font-weight:600;margin:74px 0 6px;letter-spacing:-.02em;
  border-top:1px solid #272C31;padding-top:40px}
h2.grp span{color:#9AA3AC;font-size:19px;font-weight:400;margin-right:0;margin-left:10px}
.mock{margin-top:48px}
.lab{display:flex;align-items:baseline;gap:18px}
.lab b{color:#F3DC45;font-size:30px;font-weight:700}
.lab h3{color:#fff;font-size:30px;font-weight:600;letter-spacing:-.02em}
.why{color:#9AA3AC;font-size:19px;line-height:1.6;margin:12px 0 22px;max-width:1040px}
.stage{position:relative;width:100%;aspect-ratio:16/9;border-radius:18px;overflow:hidden;
  background:#fff;box-shadow:0 26px 70px rgba(0,0,0,.5)}
.mframe{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}
.mframe .sl{position:absolute;inset:0;opacity:1;visibility:visible;background:#fff}
.mframe .st{opacity:1}
</style>
"""

DESIGNS = r"""
/* ------------------------------------------------------------------
   icons, redrawn flat and readable at slide size
   ------------------------------------------------------------------ */
function ic2(cx,cy,r,bodyPath,col){
  const k=(r*2)/48;
  return '<g transform="translate('+(cx-r).toFixed(1)+' '+(cy-r).toFixed(1)+') scale('+
    k.toFixed(4)+')" fill="none" stroke="'+(col||'#111315')+'" stroke-width="4" '+
    'stroke-linecap="round" stroke-linejoin="round">'+bodyPath+'</g>';
}
/* a topic is a hashtag: the one symbol a room reads instantly */
function icTopic(cx,cy,r,col){
  return ic2(cx,cy,r,'<path d="M17 7 13 41"/><path d="M35 7 31 41"/>'+
    '<path d="M8 18h34"/><path d="M6 30h34"/>', col);
}
function icClock(cx,cy,r,col){
  return ic2(cx,cy,r,'<circle cx="24" cy="26" r="17"/><path d="M24 15v11h8"/>'+
    '<path d="M18 5h12"/>', col);
}
function icPen(cx,cy,r,col){
  return ic2(cx,cy,r,'<path d="M8 40l3-10L31 10l7 7-20 20z"/><path d="M28 13l7 7"/>'+
    '<path d="M8 44h32"/>', col);
}
const SG=[
  ['Change of topic',  icTopic, 'same dominant topic', 'the topic changes',
   'Did the dominant topic change?'],
  ['Time on the page', icClock, 'more than 60 s',      '60 s or less',
   'Did they stay longer than a minute?'],
  ['Writing',          icPen,   'typed or pasted',     'only read',
   'Did they write anything down?']
];
const XP='var(--xp)', EX='var(--ex)', INK='#111315', MUT='var(--mut)', LINE='#D7DEE4';

function plumb(w, CW, GP, CH, s){
  /* the three connectors into the composite pill, and the pill itself */
  for(let i=0;i<3;i++){
    const mx=i*(CW+GP)+CW/2;
    s+='<path d="M '+mx+' '+(CH+6)+' V '+(CH+46)+' H '+(w/2)+' V '+(CH+92)+
       '" fill="none" stroke="#9AA3AC" stroke-width="4"/>';
  }
  return s+'<path d="M '+(w/2-13)+' '+(CH+86)+' L '+(w/2)+' '+(CH+110)+' L '+(w/2+13)+' '+
    (CH+86)+'Z" fill="#9AA3AC"/>'+
    '<rect x="'+(w/2-370)+'" y="'+(CH+118)+'" width="740" height="96" rx="48" fill="'+INK+'"/>'+
    '<circle cx="'+(w/2-318)+'" cy="'+(CH+166)+'" r="25" fill="#3A434C"/>'+
    '<text x="'+(w/2-318)+'" y="'+(CH+177)+'" text-anchor="middle" font-size="30" '+
    'font-weight="600" fill="#FFFFFF">4</text>'+
    '<text x="'+(w/2+28)+'" y="'+(CH+178)+'" text-anchor="middle" font-size="36" '+
    'font-weight="600" fill="#FFFFFF">Composite switching score, PC1</text>';
}

/* ---------- A · the rule is the colour ---------- */
function omA(w){
  const CW=536, GP=(w-3*CW)/2, CH=358, H=CH+250;
  let s='<svg viewBox="0 0 '+w+' '+H+'">';
  SG.forEach(function(g,i){
    const x=i*(CW+GP);
    s+='<rect x="'+x+'" y="0" width="'+CW+'" height="'+CH+'" rx="30" fill="#FFFFFF" '+
       'stroke="'+LINE+'" stroke-width="3"/>'+
       '<circle cx="'+(x+48)+'" cy="76" r="25" fill="'+INK+'"/>'+
       '<text x="'+(x+48)+'" y="87" text-anchor="middle" font-size="30" font-weight="600" '+
       'fill="#FFFFFF">'+(i+1)+'</text>'+
       '<text x="'+(x+90)+'" y="89" font-size="38" font-weight="600" fill="'+INK+'">'+
       g[0]+'</text>'+
       g[1](x+CW-56, 76, 26, '#C3CBD3')+
       /* the two rules, each in its own colour */
       '<rect x="'+(x+36)+'" y="136" width="'+(CW-72)+'" height="92" rx="24" fill="'+XP+'"/>'+
       '<text x="'+(x+60)+'" y="172" font-size="23" font-weight="700" fill="#7A5415" '+
       'letter-spacing="1.4">EXPLOITATION</text>'+
       '<text x="'+(x+60)+'" y="206" font-size="28" fill="#13171A">'+g[2]+'</text>'+
       '<rect x="'+(x+36)+'" y="240" width="'+(CW-72)+'" height="92" rx="24" fill="'+EX+'"/>'+
       '<text x="'+(x+60)+'" y="276" font-size="23" font-weight="700" fill="#2C5585" '+
       'letter-spacing="1.4">EXPLORATION</text>'+
       '<text x="'+(x+60)+'" y="310" font-size="28" fill="#13171A">'+g[3]+'</text>';
  });
  return plumb(w,CW,GP,CH,s)+'</svg>';
}

/* ---------- B · one card, cut in two ---------- */
function omB(w){
  const CW=536, GP=(w-3*CW)/2, CH=358, HD=116, H=CH+250;
  let s='<svg viewBox="0 0 '+w+' '+H+'">'+
    '<defs><clipPath id="cb"><rect x="0" y="0" width="'+CW+'" height="'+CH+'" rx="30"/>'+
    '</clipPath></defs>';
  SG.forEach(function(g,i){
    const x=i*(CW+GP);
    s+='<g clip-path="url(#cb)" transform="translate('+x+' 0)">'+
       '<rect x="0" y="0" width="'+CW+'" height="'+CH+'" fill="#FFFFFF"/>'+
       '<rect x="0" y="'+HD+'" width="'+CW+'" height="'+((CH-HD)/2)+'" fill="'+XP+'"/>'+
       '<rect x="0" y="'+(HD+(CH-HD)/2)+'" width="'+CW+'" height="'+((CH-HD)/2)+'" fill="'+EX+'"/>'+
       '</g>'+
       '<rect x="'+x+'" y="0" width="'+CW+'" height="'+CH+'" rx="30" fill="none" '+
       'stroke="'+LINE+'" stroke-width="3"/>'+
       '<circle cx="'+(x+48)+'" cy="64" r="25" fill="'+INK+'"/>'+
       '<text x="'+(x+48)+'" y="75" text-anchor="middle" font-size="30" font-weight="600" '+
       'fill="#FFFFFF">'+(i+1)+'</text>'+
       '<text x="'+(x+90)+'" y="77" font-size="38" font-weight="600" fill="'+INK+'">'+
       g[0]+'</text>'+
       g[1](x+CW-56, 64, 26, '#C3CBD3')+
       '<text x="'+(x+36)+'" y="'+(HD+44)+'" font-size="23" font-weight="700" '+
       'fill="#7A5415" letter-spacing="1.4">EXPLOITATION</text>'+
       '<text x="'+(x+36)+'" y="'+(HD+84)+'" font-size="29" fill="#13171A">'+g[2]+'</text>'+
       '<text x="'+(x+36)+'" y="'+(HD+(CH-HD)/2+44)+'" font-size="23" font-weight="700" '+
       'fill="#2C5585" letter-spacing="1.4">EXPLORATION</text>'+
       '<text x="'+(x+36)+'" y="'+(HD+(CH-HD)/2+84)+'" font-size="29" fill="#13171A">'+
       g[3]+'</text>';
  });
  return plumb(w,CW,GP,CH,s)+'</svg>';
}

/* ---------- C · each measure as the question it asks ---------- */
function omC(w){
  const CW=536, GP=(w-3*CW)/2, CH=358, H=CH+250;
  let s='<svg viewBox="0 0 '+w+' '+H+'">';
  SG.forEach(function(g,i){
    const x=i*(CW+GP);
    s+='<rect x="'+x+'" y="0" width="'+CW+'" height="'+CH+'" rx="30" fill="#FFFFFF" '+
       'stroke="'+LINE+'" stroke-width="3"/>'+
       '<circle cx="'+(x+48)+'" cy="60" r="25" fill="'+INK+'"/>'+
       '<text x="'+(x+48)+'" y="71" text-anchor="middle" font-size="30" font-weight="600" '+
       'fill="#FFFFFF">'+(i+1)+'</text>'+
       g[1](x+CW-60, 60, 30, INK)+
       /* the question, set large, in two lines */
       '<foreignObject x="'+(x+36)+'" y="104" width="'+(CW-72)+'" height="120">'+
       '<div xmlns="http://www.w3.org/1999/xhtml" style="font-family:Pop,sans-serif;'+
       'font-size:34px;font-weight:600;line-height:1.2;color:#111315;letter-spacing:-.015em">'+
       g[4]+'</div></foreignObject>'+
       /* the two answers */
       '<rect x="'+(x+36)+'" y="240" width="'+(CW-72)+'" height="48" rx="14" fill="'+XP+'"/>'+
       '<text x="'+(x+56)+'" y="273" font-size="27" font-weight="600" fill="#13171A">'+
       (i===0?'No':'Yes')+'</text>'+
       '<text x="'+(x+110)+'" y="273" font-size="27" fill="#13171A">'+
       '→ Exploitation</text>'+
       '<rect x="'+(x+36)+'" y="296" width="'+(CW-72)+'" height="48" rx="14" fill="'+EX+'"/>'+
       '<text x="'+(x+56)+'" y="329" font-size="27" font-weight="600" fill="#13171A">'+
       (i===0?'Yes':'No')+'</text>'+
       '<text x="'+(x+110)+'" y="329" font-size="27" fill="#13171A">'+
       '→ Exploration</text>';
  });
  return plumb(w,CW,GP,CH,s)+'</svg>';
}

function s28(fn){
  return cell({x:M,y:M,w:1792,h:952,size:'col',
    hl:'<span class="hlmain">Study 2: Wikipedia Task</span> '+
       '<span class="hlsub">Four Measures</span>',
    body:'<div class="vis" style="flex:1;min-height:0;display:flex;align-items:center">'+
      fn(1688)+'</div>'});
}

/* ================= navigation ================= */
const ACTS=['The question','Study 1 · Creativity','Study 2 · Information',
            'Study 3 · Ongoing','What is next'];

/* N1 · a rail along the foot of every slide */
function navRail(cur){
  /* the name on the left, the five acts on the right, one footer line */
  const X0=700, X1=1856, H=9, G=10, Y=1046,
        bw=((X1-X0)-G*(ACTS.length-1))/ACTS.length;
  let s='<svg style="position:absolute;left:0;top:0;width:1920px;height:1080px" '+
        'viewBox="0 0 1920 1080">'+
        '<text x="64" y="1055" font-family="Pop,sans-serif" font-size="26" '+
        'font-weight="600" fill="#111315">'+ACTS[cur]+'</text>';
  ACTS.forEach(function(a,i){
    const x=X0+i*(bw+G), on=(i===cur);
    s+='<rect x="'+x.toFixed(1)+'" y="'+Y+'" width="'+bw.toFixed(1)+'" height="'+H+
       '" rx="4.5" fill="'+(on?'#111315':'#DCE2E7')+'"/>';
  });
  return s+'</svg>';
}

/* N2 · five dots in the corner */
function navDots(cur){
  let s='<div style="position:absolute;right:64px;top:1038px;display:flex;'+
        'align-items:center;gap:14px;font-family:Pop,sans-serif">'+
        '<span style="font-size:25px;font-weight:600;color:#111315">'+ACTS[cur]+'</span>';
  for(let i=0;i<ACTS.length;i++)
    s+='<span style="width:'+(i===cur?'28':'12')+'px;height:12px;border-radius:6px;'+
       'background:'+(i===cur?'#111315':'#DCE2E7')+';display:inline-block"></span>';
  return s+'</div>';
}

/* N3 · no chrome at all, and a map at each seam instead */
function navMap(cur){
  const W=1792, H=560, bh=96, G=18;
  let s='<svg viewBox="0 0 '+W+' '+(ACTS.length*(bh+G))+'">';
  ACTS.forEach(function(a,i){
    const y=i*(bh+G), on=(i===cur);
    s+='<rect x="0" y="'+y+'" width="'+(on?W:W*0.62)+'" height="'+bh+'" rx="'+(bh/2)+
       '" fill="'+(on?'var(--c6)':'#EDF0F3')+'"/>'+
       '<text x="52" y="'+(y+bh/2+14)+'" font-size="'+(on?40:34)+'" font-weight="'+
       (on?600:500)+'" fill="'+(on?'#13171A':'#8A939B')+'">'+a+'</text>';
  });
  return s+'</svg>';
}

const MOCKS=[
['grp','שקף 28 · ארבעת המדדים',
 'שלוש גרסאות, בלי הפסים ובלי העיגול האפור. האייקונים צוירו מחדש וה-topic הוא עכשיו סולמית.'],

['A','הכלל הוא הצבע',
 'שתי ההגדרות יושבות בתוך שתי גלולות צבעוניות, בדיוק בצבעים שהקהל כבר מכיר מהקוף ומהפסים. אין נקודות קטנות לפענח, והאייקון ירד לפינה כסימן ולא ככותרת.',
 s28(omA)],
['B','כרטיס חתוך לשניים',
 'הכרטיס עצמו חצוי: החצי העליון הוא exploitation והתחתון exploration. הכי קריא מהשורה האחרונה בחדר, והכי פחות אלמנטים על המסך.',
 s28(omB)],
['C','כל מדד כשאלה',
 'הכרטיס פותח בשאלה שהמדד שואל, ומתחת שתי התשובות עם חץ. זו הגרסה שמלמדת את הכלל, לא רק מציגה אותו.',
 s28(omC)],

['grp','ניווט',
 'שלוש דרכים לתת לקהל לדעת איפה הוא נמצא בתוך שלושים הדקות. כולן מוצגות על שקף 28 כדי שתראה את העלות במקום.'],

['N1','פס התקדמות',
 'פס דק בתחתית כל שקף, חמישה מקטעים, הנוכחי בשחור ושמו מעליו. עולה 28 פיקסלים בתחתית ונקרא מרחוק. זו ההמלצה שלי.',
 cell({x:M,y:M,w:1792,h:952,size:'col',
   hl:'<span class="hlmain">Study 2: Wikipedia Task</span> '+
      '<span class="hlsub">Four Measures</span>',
   body:'<div class="vis" style="flex:1;min-height:0;display:flex;align-items:center">'+
     omA(1688)+'</div>'})+navRail(2)],
['N2','נקודות בפינה',
 'אותו מידע בחמיש נקודות קטנות ושם הפרק, בפינה התחתונה. פחות דיו על השקף, אבל פחות קריא מהשורות האחוריות.',
 cell({x:M,y:M,w:1792,h:952,size:'col',
   hl:'<span class="hlmain">Study 2: Wikipedia Task</span> '+
      '<span class="hlsub">Four Measures</span>',
   body:'<div class="vis" style="flex:1;min-height:0;display:flex;align-items:center">'+
     omA(1688)+'</div>'})+navDots(2)],
['N3','מפה בתפרים בלבד',
 'שקפי התוכן נשארים נקיים לחלוטין, ובמקום זה כל פרק נפתח בשקף מפה כמו זה. אפס רעש, אבל הקהל יודע איפה הוא רק בתפרים.',
 cell({x:M,y:M,w:1792,h:952,size:'col',
   hl:'Study 2: Information search',
   body:'<div class="vis" style="flex:1;min-height:0;display:flex;align-items:center">'+
     navMap(2)+'</div>'})]
];
"""

BODY = """
</head>
<body>
<div id="wrap">
  <div class="top">
    <h1>&#1513;&#1511;&#1507; 28 &#1493;&#1504;&#1497;&#1493;&#1493;&#1496;</h1>
    <p>&#1513;&#1511;&#1508;&#1497;&#1501; &#1495;&#1497;&#1497;&#1501;, &#1500;&#1488;
    &#1510;&#1497;&#1500;&#1493;&#1502;&#1497; &#1502;&#1505;&#1498;.</p>
  </div>
</div>
<script>
"""

TAIL = """
(function(){
  const w=document.getElementById('wrap');
  w.insertAdjacentHTML('beforeend', MOCKS.map(function(m){
    if(m[0]==='grp') return '<h2 class="grp">'+m[1]+'<span>'+m[2]+'</span></h2>';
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
out = here/"mocks/Mocks_S28.html"
out.write_text(t)

inner = t[t.index("<meta charset"):]
inner = inner.replace('<meta charset="utf-8">','',1)
inner = re.sub(r'<meta name="viewport"[^>]*>','',inner,count=1)
inner = re.sub(r'<title>.*?</title>','',inner,count=1,flags=re.S)
inner = inner.replace("</head>","",1).replace("<body>","",1)
inner = inner.replace("</body>","",1).replace("</html>","",1)
pub = here/"mocks/pub/s28.html"
pub.write_text(inner.strip())
print(out.name, out.stat().st_size//1024, "KB |", pub.name)
