"""Builds mocks/Mocks_Phase_Colours.html: slide 3 and slide 4, each in three
   colour schemes for explore and exploit. The deck's own CSS and helpers are
   reused, so only the six tokens change between versions."""
import base64, json, pathlib, re

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()
head   = src[:src.index("</head>")]
body   = src[src.index("<script>")+len("<script>"):
             src.index("/* ---------------- engine ---------------- */")]
engine = src[src.index("(function(){\n  let css='';"):
             src.index("/* The 30-second Animals task")]

THEMES = [
 ("NOW", "White and turquoise",
  "What the deck uses today. Turquoise carries exploitation and explore is "
  "simply the paper. It reads beautifully on the dark grove photographs, but "
  "on a white bento cell explore has no colour at all, which is why the bar "
  "needs a hairline and why the white frame around the Explore tile on slide 3 "
  "is almost invisible.",
  ""),
 ("A", "Amber and blue",
  "Warm for staying, cool for moving. Amber is already this deck's colour for "
  "food: every banana in the grove and every resource found is drawn in it, so "
  "exploitation inherits a meaning the slides have been teaching since slide 2. "
  "Both are saturated, so the pair reads on a white cell and on a dark "
  "photograph with the same strength, and the Explore tile finally gets a frame "
  "you can see.",
  "--ex:#2E96CF;--exi:#FFFFFF;--exl:#2E96CF;--exd:#2E96CF;--xp:#D98B1E;--xpi:#2A1B04;"),
 ("B", "Ink and paper",
  "No colour at all: exploitation is solid ink, exploration is the page. The "
  "bar becomes a barcode, which is exactly what the switching rate is. It costs "
  "the palette nothing, it survives any projector and any room, and the "
  "difference between the clumpy and the diffuse bar has never been louder. The "
  "price is that the diffuse bar reads as dense noise rather than as a rhythm.",
  "--ex:#FFFFFF;--exi:#4A525A;--exl:#C3CBD3;--exd:#8E979F;--xp:#1C1E1F;--xpi:#FFFFFF;"),
]

MOCKCSS = """
<style>
html,body{background:#EEF0F3;overflow:auto}
body{color:var(--ink)}
#wrap{max-width:1240px;margin:0 auto;padding:48px 24px 140px}
.top{padding-bottom:26px;border-bottom:1px solid #DDE1E6;margin-bottom:10px}
.top h1{font-size:clamp(28px,4vw,44px);font-weight:700;letter-spacing:-.03em;line-height:1.08}
.top p{color:var(--mut);font-size:17px;line-height:1.66;max-width:76ch;margin-top:14px}
.top p b{color:var(--ink);font-weight:500}
.mock{margin:52px 0}
.mock .lab{display:flex;align-items:baseline;gap:13px;flex-wrap:wrap}
.mock .lab b{font-size:12.5px;font-weight:600;letter-spacing:.08em;background:var(--ink);
  color:#fff;padding:4px 11px;border-radius:4px}
.mock .lab h3{font-size:22px;font-weight:600;letter-spacing:-.02em}
.mock .why{color:var(--mut);font-size:16.5px;line-height:1.66;max-width:78ch;margin:10px 0 18px}
.swatch{display:flex;gap:10px;margin:0 0 16px}
.swatch i{width:74px;height:28px;border-radius:7px;display:block;
  box-shadow:inset 0 0 0 2px var(--exl)}
.stage{position:relative;width:100%;aspect-ratio:16/9;border-radius:10px;overflow:hidden;
  background:var(--page);box-shadow:0 2px 4px rgba(16,24,32,.06),0 16px 40px rgba(16,24,32,.12)}
.stage+.stage{margin-top:16px}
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
    <h1>Explore and exploit &middot; two other colour schemes</h1>
    <p>Each block shows <b>slide 3 at its last click</b> and, under it,
       <b>slide 4</b>, because the pair has to survive two very different
       backgrounds: a white bento cell and a dark photograph. These are live
       slides, not screenshots. Nothing in the deck has changed; a choice is six
       tokens in one place.</p>
  </div>
</div>
<script>
"""

TAIL = """
const THEMES = %s;
(function(){
  const w=document.getElementById('wrap');
  let h='';
  THEMES.forEach(function(t){
    h+='<div class="mock"><div class="lab"><b>'+t[0]+'</b><h3>'+t[1]+'</h3></div>'+
       '<p class="why">'+t[2]+'</p>'+
       '<div class="swatch" style="'+t[3]+'"><i style="background:var(--ex)"></i>'+
       '<i style="background:var(--xp)"></i></div>'+
       '<div class="stage"><div class="mframe" style="'+t[3]+'">'+
         '<section class="sl on at1 at2">'+DECK[2].html+'</section></div></div>'+
       '<div class="stage"><div class="mframe" style="'+t[3]+'">'+
         '<section class="sl on">'+DECK[3].html+'</section></div></div></div>';
  });
  w.insertAdjacentHTML('beforeend', h);
  document.querySelectorAll('.st').forEach(function(e){ e.classList.add('show'); });
})();
const frame=document;
"""

FIT = """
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

t = (head + MOCKCSS + BODY + body + (TAIL % json.dumps(THEMES)) + engine + FIT)
t = t.replace('<link rel="stylesheet" href="assets/fonts2/embed4.css">',
              "<style>\n" + (here/"assets/fonts2/embed4.css").read_text() + "\n</style>")

PX = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
KEEP = {"__MONKEY_TOP__","__BANANA_ONE__","__BANANA_S1__","__BANANA_S2__","__BANANA_S3__",
        "__BANANA_S4__","__CANOPY_W__","__CANOPY_C__","__CANOPY_D__"}
tbl = re.search(r"for key, path, mime in \[(.*?)\]:", (here/"tools/build.py").read_text(), re.S).group(1)
pairs = re.findall(r'\("(__\w+?__)","([^"]+)","([^"]+)"\)', tbl)
def b64(p, mime):
    return "data:%s;base64,%s" % (mime, base64.b64encode((here/p).read_bytes()).decode())
for key, val in [("__S1__","assets/study1_deck.json"), ("__S2__","assets/study2_deck.json"),
                 ("__OVL__","assets/overlap.json"), ("__ARENA__","assets/arena.json")]:
    t = t.replace(key, (here/val).read_text())
t = t.replace("__EDA__", json.dumps({m["n"]: PX for m in
              json.loads((here/"assets/eda/index.json").read_text())}, separators=(",",":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",",":")))
for key, path, mime in pairs:
    t = t.replace(key, b64(path, mime) if key in KEEP else PX)
for m in ("__MONKEY__","__ARENA__","__LOGO","__M_","__K_","__F_","__BANANA","__CANOPY",
          "__BOOK3D__","__P_","__CFG__","__SFG","__WIKI__","__KFT__","__WTL__","__WT2",
          "__EDA__","__OVL__","__VID_"):
    assert m not in t, "unreplaced " + m
out = here/"mocks/Mocks_Phase_Colours.html"
out.write_text(t)
print(out.name, out.stat().st_size//1024, "KB")
