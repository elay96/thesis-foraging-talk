"""mocks/Mocks_S12.html: three ways to give the two internal-search tasks their
   own job on slide 12, so the slide stops implying both were used in the
   priming studies while keeping the thread to the animals the room just did."""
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
.stage{position:relative;width:100%;aspect-ratio:16/9;border-radius:16px;overflow:hidden;
  background:#fff;box-shadow:0 22px 58px rgba(0,0,0,.5)}
.mframe{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}
.mframe .sl{position:absolute;inset:0;opacity:1;visibility:visible;background:#fff}
.mframe .st{opacity:1}
/* what the three options add */
.role{font-size:25px;color:var(--mut);margin-top:14px;text-align:center;line-height:1.2}
.bridge{font-size:31px;color:var(--say);line-height:1.3;margin:0 0 22px}
.vstack{flex:1;display:flex;flex-direction:column;min-height:0;gap:16px}
.vrow{flex:1;display:flex;flex-direction:column;min-height:0;align-items:center}
.vrow .role{margin:0 0 8px}
.vrow img.wj2{max-height:100%;width:auto;object-fit:contain;min-height:0}
.vrow svg.lset{flex:1;min-height:0;width:auto;max-width:100%}
.vrule{height:2px;background:#DBE1E7;flex:0 0 auto}
.hcol.solo{flex:1;min-height:0;display:flex;flex-direction:column}
.hcol.solo svg.lset{flex:1;min-height:0;width:100%;height:auto}
</style>
"""

BODY = """
</head>
<body>
<div id="wrap">
<div class="top">
<h1>Slide 12, three ways</h1>
<p>The two tasks do not do the same job. The animals are the <b>demonstration</b>, which
the room did thirty seconds ago. The letter sets are the <b>evidence</b>, and they are
what Hills, Todd and Goldstone actually ran. Shown side by side with no distinction, the
slide says both were in the study, which is not true. Each option below gives them their
own job.</p>
</div>
</div>
<script>
"""

DESIGNS = r"""
function frame(h){ return '<section class="sl on">'+h+'</section>'; }
function spatialPanel(){
  return cell({x:108,y:108,w:790,h:864,size:'col s frm c3 pan',
    hl:'Spatial search',
    body:'<div class="hpair">'+
      '<div class="hcol"><div class="hlb">Diffuse</div>'+hillsArena('d',300)+
        hillsTrace('d',300)+'</div>'+
      '<div class="hcol"><div class="hlb">Clumpy</div>'+hillsArena('c',300)+
        hillsTrace('c',300)+'</div></div>'});
}
function s12(internalBody, foot){
  return cell({x:M,y:M,w:1792,h:952})+ spatialPanel()+
    '<div class="xarr">'+arrowR()+'</div>'+
    cell({x:998,y:108,w:814,h:864,size:'col s frm c6 pan',
      hl:'Internal search', body:internalBody})+
    '<div class="pagefoot" style="top:1026px">'+(foot||CIT.t2008)+'</div>';
}

const NOW = s12('<div class="hpair">'+
  '<div class="hcol"><div class="hlb">Animals Task</div>'+
    '<img class="wj2" src="'+K_JUMPS+'" alt=""></div>'+
  '<div class="hcol"><div class="hlb">Lexical Search Task</div>'+letterSets()+'</div>'+
  '</div>');

const A = s12('<div class="hpair">'+
  '<div class="hcol"><div class="hlb">Animals Task</div>'+
    '<img class="wj2" src="'+K_JUMPS+'" alt="">'+
    '<div class="role">what you just did</div></div>'+
  '<div class="hcol"><div class="hlb">Lexical Search Task</div>'+letterSets()+
    '<div class="role">what the study used</div></div>'+
  '</div>');

const B = s12('<div class="bridge">The same search you just did with animals, '+
  'with letters instead.</div>'+
  '<div class="hcol solo"><div class="hlb">Lexical Search Task</div>'+letterSets()+'</div>');

const C = s12('<div class="vstack">'+
  '<div class="vrow"><div class="role">what you just did</div>'+
    '<img class="wj2" src="'+K_JUMPS+'" alt=""></div>'+
  '<div class="vrule"></div>'+
  '<div class="vrow"><div class="role">what the study used</div>'+letterSets()+'</div>'+
  '</div>');

const MOCKS=[
 ['—','As it is now',
  'Both tasks, same size, same weight, no distinction. A listener reasonably concludes '+
  'that the original study ran both of them.', NOW, true],
 ['A','One line of role under each',
  'Smallest change that fixes it. Both pictures stay, the thread to the animals stays, '+
  'and the slide now says which one carries the evidence. This is the one I would take.',
  A, false],
 ['B','The letter sets alone, with a sentence',
  'The most honest and the quietest. The connection to the animals is made in words '+
  'instead of in a picture, and the panel holds only what the study actually ran. '+
  'Costs you the animals picture here.', B, false],
 ['C','A hierarchy instead of a pair',
  'Says outright that one is the door and the other is the evidence, by stacking them '+
  'rather than setting them side by side. The clearest of the three, and the busiest.',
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
KEEP = {"__HT_C__","__HT_D__","__K_JUMPS__"}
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
out = here/"mocks/Mocks_S12.html"; out.write_text(t)
inner = t[t.index("<meta charset"):]
inner = inner.replace('<meta charset="utf-8">','',1)
inner = re.sub(r'<meta name="viewport"[^>]*>','',inner,count=1)
inner = re.sub(r'<title>.*?</title>','',inner,count=1,flags=re.S)
inner = re.sub(r'<link rel="icon"[^>]*>','',inner,count=1)
inner = inner.replace("</head>","",1).replace("<body>","",1)
inner = inner.replace("</body>","",1).replace("</html>","",1)
(here/"mocks/pub/s12.html").write_text(inner.strip())
print(out.name, out.stat().st_size//1024, "KB")
