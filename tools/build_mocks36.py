"""Builds mocks/Mocks_S3_S6.html: the deck's own CSS, helpers and DECK,
   plus the alternative designs for slides 3 and 6, each on a scaled frame."""
import base64, json, pathlib, re, importlib.util

here = pathlib.Path(__file__).parent.parent
src  = (here/"bento.html").read_text()

head   = src[:src.index("</head>")]
body   = src[src.index("<script>")+len("<script>"):
             src.index("/* ---------------- engine ---------------- */")]
engine = src[src.index("(function(){\n  let css='';"):
             src.index("/* The 30-second Animals task")]

MOCKCSS = """
<style>
html,body{background:#EEF0F3;overflow:auto}
body{color:var(--ink)}
#wrap{max-width:1240px;margin:0 auto;padding:48px 24px 140px}
.top{padding-bottom:26px;border-bottom:1px solid #DDE1E6;margin-bottom:10px}
.top h1{font-size:clamp(28px,4vw,44px);font-weight:700;letter-spacing:-.03em;line-height:1.08}
.top p{color:var(--mut);font-size:17px;line-height:1.66;max-width:76ch;margin-top:14px}
.top p b{color:var(--ink);font-weight:500}
h2.sec{font-size:27px;font-weight:700;letter-spacing:-.02em;margin:58px 0 16px}
h2.sec small{display:block;font-size:16.5px;font-weight:400;color:var(--mut);
  line-height:1.6;margin-top:8px;max-width:76ch}
.mock{margin-bottom:48px}
.mock .lab{display:flex;align-items:baseline;gap:13px;flex-wrap:wrap}
.mock .lab b{font-size:12.5px;font-weight:600;letter-spacing:.08em;background:var(--ink);
  color:#fff;padding:4px 11px;border-radius:4px}
.mock .lab h3{font-size:22px;font-weight:600;letter-spacing:-.02em}
.mock .why{color:var(--mut);font-size:16.5px;line-height:1.66;max-width:78ch;margin:10px 0 18px}
.mock .why b{color:var(--ink);font-weight:500}
.stage{position:relative;width:100%;aspect-ratio:16/9;border-radius:10px;overflow:hidden;
  background:var(--page);box-shadow:0 2px 4px rgba(16,24,32,.06),0 16px 40px rgba(16,24,32,.12)}
.mframe{position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;
  background:var(--page)}
.sl{transition:none}

/* only the mocks use these */
.cell.ph.nar .hl{max-width:740px}
.cell.ph.nar .say{max-width:700px;font-size:33px}
.mstrip{position:absolute;border-radius:18px;overflow:hidden;display:flex;
  box-shadow:0 10px 26px rgba(14,17,19,.12)}
.mstrip .seg{height:100%;display:flex;align-items:center;justify-content:center;
  font-size:26px;font-weight:600}
.mstrip .seg.e{background:#FFFFFF;color:#58626A;box-shadow:inset 0 0 0 2px #D7DEE4}
.mstrip .seg.x{background:#2FBFA8;color:#07201C}
.mtile{position:absolute;border-radius:22px;overflow:hidden;background-size:cover;
  background-position:center;box-shadow:0 16px 40px rgba(14,17,19,.18)}
.mtile b{position:absolute;left:24px;bottom:18px;color:#fff;font-size:42px;font-weight:600;
  text-shadow:0 2px 16px rgba(0,0,0,.65);z-index:4}
.mtile:after{content:"";position:absolute;left:0;right:0;bottom:0;height:140px;
  background:linear-gradient(0deg,rgba(6,10,6,.72),rgba(6,10,6,0))}
.kbook{position:absolute;mix-blend-mode:multiply;
  -webkit-mask-image:radial-gradient(ellipse 74% 74% at 50% 50%,#000 56%,transparent 100%);
  mask-image:radial-gradient(ellipse 74% 74% at 50% 50%,#000 56%,transparent 100%)}
.mcard{position:absolute;background:#fff;border-radius:22px;padding:30px 34px;
  box-shadow:0 14px 36px rgba(14,17,19,.10)}
</style>
"""

BODY = """
</head>
<body>
<div id="wrap">
  <div class="top">
    <h1>Slides 3 and 6 &middot; options</h1>
    <p>Each block is the live slide at full size, scaled down, not a screenshot: the
       animations run, the type is the deck's type, and whatever you pick drops into
       <b>bento.html</b> unchanged. <b>NOW</b> is what is on the slide today, so you can
       compare like with like. Nothing in the deck has been changed yet.</p>
  </div>
</div>
<script>
"""

TAIL = """
/* ---- lay the mocks out ---- */
(function(){
  const w=document.getElementById('wrap');
  let h='';
  MOCKS.forEach(function(m){
    if(m.sec){ h+='<h2 class="sec">'+m.sec+'<small>'+(m.secsub||'')+'</small></h2>'; return; }
    h+='<div class="mock"><div class="lab"><b>'+m.lab+'</b><h3>'+m.title+'</h3></div>'+
       '<p class="why">'+m.why+'</p>'+
       '<div class="stage"><div class="mframe"><section class="sl on">'+m.html+
       '</section></div></div></div>';
  });
  w.insertAdjacentHTML('beforeend', h);
  document.querySelectorAll('.st').forEach(function(e){ e.classList.add('show'); });
})();
const frame=document;
"""

FIT = """
function fitAll(){
  document.querySelectorAll('.stage').forEach(function(s){
    const k=s.clientWidth/1920;
    s.querySelector('.mframe').style.transform='scale('+k+')';
  });
}
addEventListener('resize',fitAll); addEventListener('load',fitAll); fitAll();
</script>
</body>
</html>
"""

t = (head + MOCKCSS + BODY + body +
     (here/"tools/mocks36.js").read_text() + TAIL + engine + FIT)

t = t.replace('<link rel="stylesheet" href="assets/fonts2/embed4.css">',
              "<style>\n" + (here/"assets/fonts2/embed4.css").read_text() + "\n</style>")

# reuse build.py's asset table verbatim
spec = importlib.util.spec_from_file_location("b", here/"tools/build.py")
tbl = re.search(r"for key, path, mime in \[(.*?)\]:", (here/"tools/build.py").read_text(), re.S).group(1)
pairs = re.findall(r'\("(__\w+?__)","([^"]+)","([^"]+)"\)', tbl)

PX = "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"
KEEP = {"__MONKEY_TOP__","__BANANA_ONE__","__BANANA_S1__","__BANANA_S2__","__BANANA_S3__",
        "__BANANA_S4__","__CANOPY_W__","__CANOPY_C__","__K_BOOKS__","__K_FAN__","__K_JUMPS__"}

def b64(p, mime):
    return "data:%s;base64,%s" % (mime, base64.b64encode((here/p).read_bytes()).decode())

t = t.replace("__S1__", (here/"assets/study1_deck.json").read_text())
t = t.replace("__S2__", (here/"assets/study2_deck.json").read_text())
t = t.replace("__OVL__", (here/"assets/overlap.json").read_text())
t = t.replace("__ARENA__", (here/"assets/arena.json").read_text())
eda = {m["n"]: PX for m in json.loads((here/"assets/eda/index.json").read_text())}
t = t.replace("__EDA__", json.dumps(eda, separators=(",", ":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",", ":")))
for key, path, mime in pairs:
    t = t.replace(key, b64(path, mime) if key in KEEP else PX)
for m in ("__MONKEY__","__ARENA__","__LOGO","__M_","__K_","__F_","__BANANA","__CANOPY",
          "__CFG__","__SFG","__WIKI__","__KFT__","__WTL__","__WT2","__EDA__","__OVL__","__VID_"):
    assert m not in t, "unreplaced " + m
out = here/"mocks/Mocks_S3_S6.html"
out.write_text(t)
print(out.name, out.stat().st_size//1024, "KB")
