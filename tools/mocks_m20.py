"""Builds mocks/Mocks_M20.html: two designs for the three-measures slide, and
   three layouts for the bar under the deck."""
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
h2.grp span{color:#9AA3AC;font-size:19px;font-weight:400;margin-left:10px}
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

/* the bar, shown at its real size */
.barwrap{border-radius:14px;overflow:hidden;box-shadow:0 18px 44px rgba(0,0,0,.45)}
.bar{height:52px;display:flex;align-items:center;gap:14px;padding:0 32px 0 16px;
  background:#0B0D0F;color:#7D858E;font-size:11px;font-weight:500;letter-spacing:.12em;
  text-transform:uppercase;white-space:nowrap;font-family:'Pop',sans-serif}
.bar .sp{flex:1}
.bar b{color:#C7CED5;font-weight:500}
.bar .nav{font:inherit;font-size:20px;line-height:1;color:#C7CED5;
  background:rgba(255,255,255,.10);border:1px solid rgba(255,255,255,.18);border-radius:8px;
  width:38px;height:30px;display:flex;align-items:center;justify-content:center;padding:0;
  letter-spacing:0}
.bar .grp{display:flex;gap:6px}
.bar .dot{opacity:.34;letter-spacing:0}
.bar .hint{color:#6D757E}
.bar .count{color:#C7CED5;background:rgba(255,255,255,.08);
  border:1px solid rgba(255,255,255,.12);border-radius:999px;padding:4px 13px;
  letter-spacing:.08em}
.bar .keys{display:flex;gap:5px;align-items:center;letter-spacing:0;font-size:12px;
  color:#6D757E}
.bar .key{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);
  border-radius:5px;padding:2px 7px;color:#9AA3AC;font-size:11px;letter-spacing:.04em}
.bar .here{display:flex;align-items:baseline;gap:10px}
.bar .here .n{color:#C7CED5}
</style>
"""

DESIGNS = r"""
/* three small marks, one per measure */
function icSwitch(cx,cy,r,col){
  return ico(cx,cy,r,'<path d="M8 17h26l-7-7"/><path d="M40 31H14l7 7"/>', col);
}
function icClusters(cx,cy,r,col){
  return ico(cx,cy,r,
    '<circle cx="14" cy="15" r="5"/><circle cx="25" cy="22" r="5"/><circle cx="14" cy="29" r="5"/>'+
    '<circle cx="39" cy="36" r="5"/>', col);
}
function icStay(cx,cy,r,col){
  return ico(cx,cy,r,
    '<circle cx="24" cy="24" r="17"/><path d="M24 7a17 17 0 0 1 14.7 25.5L24 24Z" '+
    'fill="'+(col||'#111315')+'" stroke="none"/>', col);
}
const M3=[
  ['Switching rate',     icSwitch,  'how often the player moved between exploring and keeping'],
  ['Number of clusters', icClusters,'how many families of shapes the player settled into'],
  ['Tendency to exploit',icStay,    'how much of the session went into working one family']
];

/* ---------- A · three cards, the shape slide 28 uses ---------- */
function m3A(w){
  const GP=34, CW=(w-2*GP)/3, CH=392, LINE='#D7DEE4';
  let s='<svg viewBox="0 0 '+w+' '+CH+'">';
  M3.forEach(function(g,i){
    const x=i*(CW+GP);
    s+='<rect x="'+x+'" y="0" width="'+CW.toFixed(1)+'" height="'+CH+'" rx="34" '+
       'fill="#FFFFFF" stroke="'+LINE+'" stroke-width="3"/>'+
       '<circle cx="'+(x+76)+'" cy="84" r="30" fill="#111315"/>'+
       '<text x="'+(x+76)+'" y="97" text-anchor="middle" font-size="36" '+
       'font-weight="600" fill="#FFFFFF">'+(i+1)+'</text>'+
       g[1](x+CW-72, 84, 28, '#C3CBD3')+
       '<foreignObject x="'+(x+44)+'" y="146" width="'+(CW-88).toFixed(1)+'" height="110">'+
       '<div xmlns="http://www.w3.org/1999/xhtml" style="font-family:Pop,sans-serif;'+
       'font-size:44px;font-weight:600;line-height:1.14;color:#111315;'+
       'letter-spacing:-.022em">'+g[0]+'</div></foreignObject>'+
       '<foreignObject x="'+(x+44)+'" y="266" width="'+(CW-88).toFixed(1)+'" height="110">'+
       '<div xmlns="http://www.w3.org/1999/xhtml" style="font-family:Pop,sans-serif;'+
       'font-size:28px;font-weight:400;line-height:1.3;color:#5C646C">'+g[2]+'</div>'+
       '</foreignObject>';
  });
  return s+'</svg>';
}

/* ---------- B · three rows, read like a list of outcomes ---------- */
function m3B(w){
  const RH=168, GP=18, H=3*RH+2*GP;
  let s='<svg viewBox="0 0 '+w+' '+H+'">';
  M3.forEach(function(g,i){
    const y=i*(RH+GP);
    s+='<rect x="0" y="'+y+'" width="'+w+'" height="'+RH+'" rx="30" fill="#FFFFFF" '+
       'stroke="#D7DEE4" stroke-width="3"/>'+
       '<circle cx="76" cy="'+(y+RH/2)+'" r="30" fill="#111315"/>'+
       '<text x="76" y="'+(y+RH/2+13)+'" text-anchor="middle" font-size="36" '+
       'font-weight="600" fill="#FFFFFF">'+(i+1)+'</text>'+
       g[1](146, y+RH/2, 26, '#C3CBD3')+
       '<text x="206" y="'+(y+RH/2+14)+'" font-size="44" font-weight="600" '+
       'fill="#111315">'+g[0]+'</text>'+
       '<text x="'+(w-44)+'" y="'+(y+RH/2+11)+'" text-anchor="end" font-size="29" '+
       'fill="#5C646C">'+g[2]+'</text>';
  });
  return s+'</svg>';
}

function m20(fn){
  return cell({x:M,y:M,w:1792,h:952,size:'col',
    hl:'Study 1: Three Measures',
    body:'<div class="m3w">'+fn(1688)+'</div>'});
}

const BARS=[
['B1','Quiet',
 'Only what you touch: the act on the left, the two buttons and the counter on the '+
 'right. The key hints disappear, because after two minutes on stage you already '+
 'know them and the room does not need to read them.',
 '<div class="bar"><span>Study 1 &middot; Creativity</span><span class="sp"></span>'+
 '<span class="grp"><span class="nav">&#8249;</span><span class="nav">&#8250;</span></span>'+
 '<span class="count"><b>17 / 38</b></span></div>'],
['B2','Keys as keys',
 'The hints become key caps rather than sentences, so they read as a legend and take '+
 'a third of the width. This is the version I would pick: it keeps the help on screen '+
 'without it competing with the slide.',
 '<div class="bar"><span>Study 1 &middot; Creativity</span><span class="sp"></span>'+
 '<span class="keys"><span class="key">&#8592;</span><span class="key">&#8594;</span>'+
 '<span class="key">F</span></span>'+
 '<span class="dot">&bull;</span>'+
 '<span class="grp"><span class="nav">&#8249;</span><span class="nav">&#8250;</span></span>'+
 '<span class="count"><b>17 / 38</b></span></div>'],
['B3','Where you are, together',
 'The act and the number sit together on the left, as one line that answers "where am '+
 'I", and the right side is only controls. Good if you ever show this bar to the room.',
 '<div class="bar"><span class="here"><span>Study 1 &middot; Creativity</span>'+
 '<span class="n"><b>17 / 38</b></span></span><span class="sp"></span>'+
 '<span class="keys"><span class="key">&#8592;</span><span class="key">&#8594;</span>'+
 '<span class="key">F</span></span>'+
 '<span class="dot">&bull;</span>'+
 '<span class="grp"><span class="nav">&#8249;</span><span class="nav">&#8250;</span></span>'+
 '</div>']
];

const MOCKS=[
['grp','שקף 20 · שלושת המדדים',
 'שתי גרסאות, שתיהן עם הסבר קצר לכל מדד.'],
['A','כרטיסים, כמו שקף 28',
 'אותה שפה של שקף ארבעת המדדים: שלושה כרטיסים לבנים, תג מספר, סימן קטן בפינה, השם בגדול ומתחתיו שורה שמסבירה מה המדד מודד. הקהל כבר מכיר את הצורה מ-Study 2.',
 m20(m3A)],
['B','שלוש שורות',
 'כל מדד הוא שורה רוחב מלא: מספר ושם משמאל, ההסבר מימין. נקרא כמו רשימת משתנים תלויים בפרוטוקול, וזה בדיוק מה שהם.',
 m20(m3B)]
];
"""

BODY = """
</head>
<body>
<div id="wrap">
  <div class="top">
    <h1>&#1513;&#1511;&#1507; 20 &#1493;&#1513;&#1493;&#1512;&#1514; &#1492;&#1504;&#1497;&#1493;&#1493;&#1496;</h1>
    <p>&#1513;&#1511;&#1508;&#1497;&#1501; &#1495;&#1497;&#1497;&#1501;, &#1500;&#1488; &#1510;&#1497;&#1500;&#1493;&#1502;&#1497; &#1502;&#1505;&#1498;. &#1492;&#1513;&#1493;&#1512;&#1493;&#1514; &#1500;&#1502;&#1496;&#1492; &#1502;&#1493;&#1510;&#1490;&#1493;&#1514; &#1489;&#1490;&#1493;&#1491;&#1500; &#1492;&#1488;&#1502;&#1497;&#1514;&#1497;.</p>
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
  w.insertAdjacentHTML('beforeend',
    '<h2 class="grp">\\u05e9\\u05d5\\u05e8\\u05ea \\u05d4\\u05e0\\u05d9\\u05d5\\u05d5\\u05d8 '+
    '<span>\\u05d1\\u05d2\\u05d5\\u05d3\\u05dc \\u05d4\\u05d0\\u05de\\u05d9\\u05ea\\u05d9 '+
    '\\u05e9\\u05dc\\u05d4, 52 \\u05e4\\u05d9\\u05e7\\u05e1\\u05dc\\u05d9\\u05dd</span></h2>');
  w.insertAdjacentHTML('beforeend', BARS.map(function(m){
    return '<div class="mock"><div class="lab"><b>'+m[0]+'</b><h3>'+m[1]+'</h3></div>'+
      '<p class="why">'+m[2]+'</p><div class="barwrap">'+m[3]+'</div></div>';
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
out = here/"mocks/Mocks_M20.html"; out.write_text(t)
inner = t[t.index("<meta charset"):]
inner = inner.replace('<meta charset="utf-8">','',1)
inner = re.sub(r'<meta name="viewport"[^>]*>','',inner,count=1)
inner = re.sub(r'<title>.*?</title>','',inner,count=1,flags=re.S)
inner = inner.replace("</head>","",1).replace("<body>","",1)
inner = inner.replace("</body>","",1).replace("</html>","",1)
(here/"mocks/pub/m20.html").write_text(inner.strip())
print(out.name, out.stat().st_size//1024, "KB")
