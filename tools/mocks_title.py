"""Builds mocks/Mocks_Title.html: four ways to arrange slide 1, so that the
   four kinds of search in the title and the four pills under it agree.

   All four use 'Creative search' rather than 'Creativity', because that is the
   term Yuval Hart uses himself: 'creative search' runs through the abstract and
   body of Hart et al. (2018), Creative exploration as a scale-invariant search
   on a meaning landscape, and through the abstract of Hart et al. (2022), The
   development of creative search strategies, Cognition 225. 'Creative foraging'
   names the task in both. It also makes the four read as one series."""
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
.top p b{color:#F3DC45;font-weight:600}
.mock{margin-top:52px}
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

BODY = """
</head>
<body>
<div id="wrap">
<div class="top">
<h1>Slide 1, three titles</h1>
<p>All three carry the four pills, and all three say <b>Creative search</b> rather than
Creativity, which is the term Yuval Hart uses in his own abstracts and which makes the
four read as one series. What is left to choose is how technical the headline should be.</p>
</div>
</div>
<script>
"""

DESIGNS = r"""
const NAMES=[['Spatial search','var(--c3)'],['Internal search','var(--c6)'],
             ['Creative search','var(--c5)'],['Information search','var(--c8)']];
const SHORT=[['Spatial','var(--c3)'],['Internal','var(--c6)'],
             ['Creative','var(--c5)'],['Information','var(--c8)']];

function foot(){
  return '<div style="position:absolute;left:52px;bottom:52px">'+
    '<div class="nm">Elay Guez</div>'+
    '<div class="nw">Advisors: Kinneret Teodorescu and Yoed Kenett</div></div>';
}
function titleSlide(hl, pills, say){
  return cell({x:64,y:64,w:1792,h:952,size:'xl', hl:hl,
    say:say||null,
    body:(pills?pillRow(pills):'')+foot()});
}

const MOCKS=[
 ['B','The Relationship Between Different Kinds of Search',
  'Plain and open. Says the subject in one breath and lets the four pills do the '+
  'naming. Nothing to look up, nothing to defend.',
  titleSlide('The Relationship Between Different Kinds of Search', NAMES)],

 ['E','The Relationship Between Cognitive Search Processes',
  'The field\'s own words. Hills, Todd and Goldstone (2008) is titled Search in '+
  'external and internal spaces: evidence for generalized cognitive search processes, '+
  'so the room hears the tradition the work sits in from the first slide. The plural '+
  'does not give the answer away either: the relationship between them is the question.',
  titleSlide('The Relationship Between Cognitive Search Processes', NAMES)],

 ['F','Cognitive Search Across Four Domains',
  'The same vocabulary, half the words, and it names the design rather than the '+
  'subject. Shortest of the three and the only one that says how many.',
  titleSlide('Cognitive Search Across Four Domains', NAMES)]
];
"""

TAIL = r"""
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
                 ("__SFGR__","assets/sfg_real.json"), ("__SFGX__","assets/sfg_x.json")]:
    t = t.replace(key, (here/val).read_text())
t = t.replace("__EDA__", json.dumps({m["n"]: PX for m in
              json.loads((here/"assets/eda/index.json").read_text())}, separators=(",",":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",",":")))
out = here/"mocks/Mocks_Title.html"; out.write_text(t)
inner = t[t.index("<meta charset"):]
inner = inner.replace('<meta charset="utf-8">','',1)
inner = re.sub(r'<meta name="viewport"[^>]*>','',inner,count=1)
inner = re.sub(r'<title>.*?</title>','',inner,count=1,flags=re.S)
inner = re.sub(r'<link rel="icon"[^>]*>','',inner,count=1)
inner = inner.replace("</head>","",1).replace("<body>","",1)
inner = inner.replace("</body>","",1).replace("</html>","",1)
(here/"mocks/pub/title.html").write_text(inner.strip())
print(out.name, out.stat().st_size//1024, "KB")
