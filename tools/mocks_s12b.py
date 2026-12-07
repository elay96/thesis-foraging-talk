"""mocks/Mocks_S12B.html: slide 12 after checking the 2008 method. A letter set
   is never revisited, so the pretest and the posttest cannot show the same
   three sets. Two ways to fix it."""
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
.role{font-size:24px;color:var(--mut);margin-top:12px;line-height:1.24}
.lsw{flex:1;min-height:0;display:flex}
.lsw svg.lset{width:100%;height:100%;min-height:0}
</style>
"""

BODY = """
</head>
<body>
<div id="wrap">
<div class="top">
<h1>Slide 12, after reading the 2008 method</h1>
<p>The paper is explicit: <b>&ldquo;After leaving a letter set, participants could not visit it again.&rdquo;</b> Training was one set, the pretest was three sets, and the posttest ran until thirty correct words were found. So the Before and After panels cannot show the same three letter sets, which is what slide 12 does today. The fix is small; the only question is whether the panel also carries the stopping rule.</p>
</div>
</div>
<script>
"""

DESIGNS = r"""
function frame(h){ return '<section class="sl on">'+h+'</section>'; }

/* the same picture as the deck, with its three cards given from outside */
function lset(SET){
  const CW=236, CH=182, OX=66, OY=132, LINE='#D7DEE4';
  let s='<svg class="lset" viewBox="0 0 '+(CW+2*OX+8)+' '+(CH+2*OY+8)+'">';
  SET.forEach(function(q,i){
    const x=4+i*OX, y=4+i*OY;
    s+='<rect x="'+x+'" y="'+y+'" width="'+CW+'" height="'+CH+'" rx="14" fill="#FFFFFF" '+
       'stroke="'+LINE+'" stroke-width="3"/>'+
       '<text x="'+(x+22)+'" y="'+(y+44)+'" font-size="30" font-weight="600" '+
       'fill="#111315">“'+q[0]+'”</text>';
    q[1].forEach(function(w,k){
      const ty=y+88+k*34;
      s+= w ? '<text x="'+(x+22)+'" y="'+ty+'" font-size="26" fill="#39414A">'+w+'</text>'
            : '<path d="M '+(x+22)+' '+(ty-8)+' h 74" stroke="#C3CBD3" '+
              'stroke-width="4" stroke-linecap="round"/>';
    });
  });
  return s+'</svg>';
}
/* SULMPA with SLAP and PLUM is the paper's own worked example, so it belongs
   in the pretest. The posttest sets are different, because they have to be. */
const PRE  = [['SULMPA',['LAMP','SPAM','MAP']],
              ['TRIANGLE',[null,null,null]],
              ['NISETL',[null,null,null]]];
const POST = [['DROSEW',['WORDS','SWORD','ROWED']],
              ['TRECAS',[null,null,null]],
              ['MOTRES',[null,null,null]]];

function s12(preSet, postSet, afterLabel){
  return cell({x:M,y:M,w:1792,h:952})+
    cell({x:108,y:108,w:452,h:864,size:'col s frm c6 pan',
      hl:'Internal search',
      body:'<div class="hlb">Before</div><div class="lsw">'+lset(preSet)+'</div>'+
        '<div class="role">the same search you just did with animals</div>'})+
    '<div class="xarr" style="left:560px">'+arrowR()+'</div>'+
    cell({x:660,y:108,w:600,h:864,size:'col s frm c3 pan',
      hl:'Spatial search',
      body:'<div class="hpair">'+
        '<div class="hcol"><div class="hlb">Diffuse</div>'+hillsArena('d',226)+
          hillsTrace('d',226)+'</div>'+
        '<div class="hcol"><div class="hlb">Clumpy</div>'+hillsArena('c',226)+
          hillsTrace('c',226)+'</div></div>'})+
    '<div class="xarr" style="left:1260px">'+arrowR()+'</div>'+
    cell({x:1360,y:108,w:452,h:864,size:'col s frm c6 pan',
      hl:'Internal search',
      body:'<div class="hlb">'+afterLabel+'</div><div class="lsw">'+lset(postSet)+'</div>'+
        '<div class="role" style="visibility:hidden">the same search you just did '+
        'with animals</div>'})+
    '<div class="pagefoot" style="top:1026px">'+CIT.s2008+'</div>';
}

const NOW = s12(PRE, PRE, 'After');
const A   = s12(PRE, POST, 'After');
const B   = s12(PRE, POST, 'After · until 30 words are found');

const MOCKS=[
 ['—','As it is now',
  'The same three letter sets on both sides. The paper says a set is never shown twice, '+
  'so this reads as a repeated item, and a listener who knows the paper will catch it. '+
  'It also quietly undermines slide 13, because if it were the same sets, the +17.1 s '+
  'could just be practice.', NOW, true],
 ['A','Different letter sets after',
  'The whole fix, and nothing else. SULMPA stays on the left because SLAP and PLUM are '+
  'the paper’s own worked example, so it belongs in the pretest. Three new sets on '+
  'the right. Nothing else on the slide moves. This is the one I would take.', A, false],
 ['B','Different sets, and the stopping rule in the label',
  'Same as A, plus the posttest label carries the method fact: the pretest was exactly '+
  'three sets, the posttest ran until thirty correct words were found, so the number of '+
  'cards on the right is not fixed. More honest, slightly busier, and it invites a '+
  'question you may not want at that moment.', B, false]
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
out = here/"mocks/Mocks_S12B.html"; out.write_text(t)
inner = t[t.index("<meta charset"):]
inner = inner.replace('<meta charset="utf-8">','',1)
inner = re.sub(r'<meta name="viewport"[^>]*>','',inner,count=1)
inner = re.sub(r'<title>.*?</title>','',inner,count=1,flags=re.S)
inner = re.sub(r'<link rel="icon"[^>]*>','',inner,count=1)
inner = inner.replace("</head>","",1).replace("<body>","",1)
inner = inner.replace("</body>","",1).replace("</html>","",1)
(here/"mocks/pub/s12b.html").write_text(inner.strip())
print(out.name, out.stat().st_size//1024, "KB")
