"""mocks/Mocks_Prime.html: where the word 'prime' goes back in, and how slide 12
   can show that the internal task was measured before the spatial one as well."""
import base64, json, pathlib, re

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()
head = src[:src.index("</head>")]
body = src[src.index("<script>")+len("<script>"):
           src.index("/* ---------------- engine ---------------- */")]

MOCKCSS = """
<style>
html,body{background:#0E1113;overflow:auto;height:auto}
#wrap{max-width:1560px;margin:0 auto;padding:56px 32px 120px}
.top h1{color:#fff;font-size:40px;font-weight:600;letter-spacing:-.02em}
.top p{color:#9AA3AC;font-size:19px;line-height:1.6;margin-top:14px;max-width:1040px}
.top p b{color:#F3DC45;font-weight:600}
h2.grp{color:#fff;font-size:30px;font-weight:600;margin:70px 0 6px;letter-spacing:-.02em;
  border-top:1px solid #272C31;padding-top:38px}
.why{color:#9AA3AC;font-size:19px;line-height:1.6;margin:12px 0 10px;max-width:1040px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:22px}
.one .tag{color:#7D858E;font-size:12px;font-weight:700;letter-spacing:.12em;
  text-transform:uppercase;margin:0 0 8px}
.one.aft .tag{color:#F3DC45}
.stage{position:relative;width:100%;aspect-ratio:16/9;border-radius:14px;overflow:hidden;
  background:#fff;box-shadow:0 20px 54px rgba(0,0,0,.5)}
.mframe{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0}
.mframe .sl{position:absolute;inset:0;opacity:1;visibility:visible;background:#fff}
.mframe .st{opacity:1}
</style>
"""

BODY = """
</head>
<body>
<div id="wrap">
<div class="top">
<h1>Where the word prime goes back in</h1>
<p>Three places it could be introduced, each shown as the slide is now and as it
would be. Under them, the thing you spotted on slide 12: the internal task was run
<b>before</b> the spatial task as well, and the slide does not say so.</p>
</div>
</div>
<script>
"""

DESIGNS = r"""
/* M and G already come from the deck body */
function frame(h){ return '<section class="sl on">'+h+'</section>'; }

/* ---- slide 9, as it is and with one word on the arrow ---- */
function s9(label){
  return cell({x:M,y:M,w:1792,h:952})+
    cell({x:108,y:108,w:790,h:864,size:'col s frm c3 pan',
      hl:'Spatial search',
      body:'<div class="hpair">'+
        '<div class="hcol"><div class="hlb">Diffuse</div>'+hillsArena('d',300)+
          hillsTrace('d',300)+'</div>'+
        '<div class="hcol"><div class="hlb">Clumpy</div>'+hillsArena('c',300)+
          hillsTrace('c',300)+'</div></div>'})+
    '<div class="xarr">'+(label?'<div class="xlab">primes</div>':'')+arrowR()+'</div>'+
    cell({x:998,y:108,w:814,h:864,size:'col s frm c6 pan',hl:'Internal search'})+
    '<div class="pagefoot" style="top:1026px">'+CIT.s2008+'</div>';
}

/* ---- slide 14, as it is and with a line that names the prime ---- */
function s14(say){
  return cell({x:M,y:M,w:1792,h:952,
    hl:'Our hypothesis: if a CESP exists, a change in spatial search '+
      'may transfer to other domains',
    say:say||null,
    body:'<div class="dgm low">'+transfer(1688,null,true,false)+'</div>'});
}

/* ---- slide 19, as it is and with the word in the method ---- */
function s19(say){
  return cell({x:M,y:M,w:1792,h:952,
    hl:'Study 1: Method',
    say:say||null,
    vis:assignment(1688,{sub:{left:'5 rounds · 2 min each',right:'1 round · 10 min'}})});
}

/* ---- slide 12, as it is and as the design actually ran ---- */
function s12old(){
  return cell({x:M,y:M,w:1792,h:952})+
    cell({x:108,y:108,w:790,h:864,size:'col s frm c3 pan',
      hl:'Spatial search',
      body:'<div class="hpair">'+
        '<div class="hcol"><div class="hlb">Diffuse</div>'+hillsArena('d',300)+
          hillsTrace('d',300)+'</div>'+
        '<div class="hcol"><div class="hlb">Clumpy</div>'+hillsArena('c',300)+
          hillsTrace('c',300)+'</div></div>'})+
    '<div class="xarr">'+arrowR()+'</div>'+
    cell({x:998,y:108,w:814,h:864,size:'col s frm c6 pan',
      hl:'Internal search',
      body:'<div class="hpair">'+
        '<div class="hcol"><div class="hlb">Animals Task</div>'+
          '<img class="wj2" src="'+K_JUMPS+'" alt=""></div>'+
        '<div class="hcol"><div class="hlb">Lexical Search Task</div>'+
          letterSets()+'</div></div>'})+
    '<div class="pagefoot" style="top:1026px">'+CIT.t2008+'</div>';
}
function s12new(){
  const P1=452, P2=600, AW=100;
  const x1=108, a1=x1+P1, x2=a1+AW, a2=x2+P2, x3=a2+AW;
  return cell({x:M,y:M,w:1792,h:952})+
    cell({x:x1,y:108,w:P1,h:864,size:'col s frm c6 pan',
      hl:'Internal search',
      body:'<div class="hlb" style="margin:0 0 10px">Before</div>'+
        '<div class="lsw">'+letterSets()+'</div>'})+
    '<div class="xarr" style="left:'+(a1)+'px;top:510px"><div class="xlab">primes</div>'+
      arrowR()+'</div>'+
    cell({x:x2,y:108,w:P2,h:864,size:'col s frm c3 pan',
      hl:'Spatial search',
      body:'<div class="hpair">'+
        '<div class="hcol"><div class="hlb">Diffuse</div>'+hillsArena('d',226)+
          hillsTrace('d',226)+'</div>'+
        '<div class="hcol"><div class="hlb">Clumpy</div>'+hillsArena('c',226)+
          hillsTrace('c',226)+'</div></div>'})+
    '<div class="xarr" style="left:'+(a2)+'px;top:510px">'+arrowR()+'</div>'+
    cell({x:x3,y:108,w:P1,h:864,size:'col s frm c6 pan',
      hl:'Internal search',
      body:'<div class="hlb" style="margin:0 0 10px">After</div>'+
        '<div class="lsw">'+letterSets()+'</div>'})+
    '<div class="pagefoot" style="top:1026px">The same task twice, so the measure is '+
    'each person against their own baseline &nbsp;·&nbsp; '+CIT.t2008+'</div>';
}

const GROUPS=[
 ['1 · On the arrow, slides 9 and 12',
  'The arrow between the two panels is the priming, so one word over it teaches the '+
  'concept through the picture. After this, slide 13 can go back to saying prime and '+
  'the room already knows what it means. This is the one I would take.',
  s9(false), s9(true)],
 ['2 · In your own method, slide 19',
  'Puts the word in your design rather than only in Hills, at the moment the room '+
  'sees the two arenas feeding one task.',
  s19(null), s19('Each participant is primed by one arena, then plays the Creative '+
    'Foraging Game.')],
 ['3 · Under the hypothesis, slide 14',
  'Defines prime and test in one line, right where the hypothesis is stated. '+
  'Redundant if you take the first one.',
  s14(null), s14('Ten minutes in a clumpy or diffuse arena is the prime. The next '+
    'task is the test.')],
 ['Slide 12 · the design as it actually ran',
  'You are right that the slide is wrong. The internal task was run before the spatial '+
  'task as well, and the numbers on slide 13 are the difference between the two runs. '+
  'Three panels say it: the same task, twice, with the prime in between. It also '+
  'explains the zero point without a word of method, because the room can see what the '+
  'before is.',
  s12old(), s12new()]
];
"""

TAIL = r"""
(function(){
  const w=document.getElementById('wrap');
  w.insertAdjacentHTML('beforeend', GROUPS.map(function(g){
    return '<h2 class="grp">'+g[0]+'</h2><p class="why">'+g[1]+'</p>'+
      '<div class="pair">'+
      '<div class="one"><p class="tag">As it is now</p><div class="stage">'+
        '<div class="mframe">'+frame(g[2])+'</div></div></div>'+
      '<div class="one aft"><p class="tag">Proposed</p><div class="stage">'+
        '<div class="mframe">'+frame(g[3])+'</div></div></div></div>';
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

EXTRACSS = """
<style>
.xarr .xlab{position:absolute;left:50%;top:-74px;transform:translateX(-50%);
  font-size:30px;font-weight:600;color:var(--ink);letter-spacing:-.02em;white-space:nowrap}
.lsw{flex:1;min-height:0;display:flex}
.lsw svg.lset{width:100%;height:100%;min-height:0}
</style>
"""

t = head + MOCKCSS + EXTRACSS + BODY + body + DESIGNS + TAIL
t = t.replace('<link rel="stylesheet" href="assets/fonts2/embed4.css">',
              "<style>\n" + (here/"assets/fonts2/embed4.css").read_text() + "\n</style>")
PX = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
KEEP = {"__HT_C__":"assets/lib/hills_clumpy_trace.png",
        "__HT_D__":"assets/lib/hills_diffuse_trace.png",
        "__K_JUMPS__":"assets/kin/word_jumps.png"}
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
out = here/"mocks/Mocks_Prime.html"; out.write_text(t)
inner = t[t.index("<meta charset"):]
inner = inner.replace('<meta charset="utf-8">','',1)
inner = re.sub(r'<meta name="viewport"[^>]*>','',inner,count=1)
inner = re.sub(r'<title>.*?</title>','',inner,count=1,flags=re.S)
inner = re.sub(r'<link rel="icon"[^>]*>','',inner,count=1)
inner = inner.replace("</head>","",1).replace("<body>","",1)
inner = inner.replace("</body>","",1).replace("</html>","",1)
(here/"mocks/pub/prime.html").write_text(inner.strip())
print(out.name, out.stat().st_size//1024, "KB")
