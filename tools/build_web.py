"""Builds web/index.html: the same deck, but with every asset written beside it
   as a file instead of inlined as base64, so it fits where a single file would
   not. Adds swipe and larger controls, because this build is for a phone."""
import json, pathlib, re, shutil

here = pathlib.Path(__file__).parent.parent
out  = here/"web"
assets = out/"a"
if out.exists(): shutil.rmtree(out)
assets.mkdir(parents=True)

t = (here/"bento.html").read_text()
t = t.replace('<link rel="stylesheet" href="assets/fonts2/embed4.css">',
              "<style>\n" + (here/"assets/fonts2/embed4.css").read_text() + "\n</style>")
for key, path in [("__S1__","assets/study1_deck.json"), ("__S2__","assets/study2_deck.json"),
                  ("__OVL__","assets/overlap.json"), ("__ARENA__","assets/arena.json"),
                  ("__SFGR__","assets/sfg_real.json"),
                  ("__SFGX__","assets/sfg_x.json")]:
    t = t.replace(key, (here/path).read_text())
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",", ":")))

def put(src: pathlib.Path, name: str) -> str:
    shutil.copy(src, assets/name)
    return "a/" + name

eda = {}
for m in json.loads((here/"assets/eda/index.json").read_text()):
    eda[m["n"]] = put(here/("assets/eda/%s.jpg" % m["n"]), "eda_%s.jpg" % m["n"])
t = t.replace("__EDA__", json.dumps(eda, separators=(",", ":")))

tbl = re.search(r"for key, path, mime in \[(.*?)\]:", (here/"tools/build.py").read_text(), re.S)
for key, path, mime in re.findall(r'\("(__\w+?__)","([^"]+)","([^"]+)"\)', tbl.group(1)):
    p = here/path
    t = t.replace(key, put(p, key.strip("_").lower() + p.suffix))

for m in ("__MONKEY__","__ARENA__","__SFGR__","__LOGO","__M_","__K_","__F_","__BANANA","__CANOPY",
          "__BOOK3D__","__P_","__CFG__","__SFG","__WIKI__","__KFT__","__WTL__","__WT2",
          "__EDA__","__OVL__","__VID_","assets/"):
    assert m not in t, "unreplaced " + m

MOBILE = """
<style>
/* this build is read on a phone: the two controls become thumb-sized and the
   bar gets out of the way */
@media (pointer:coarse){
  #stage{bottom:64px}
  #bar{height:64px;font-size:12px}
  #bar .nav{width:54px;height:44px;font-size:26px}
  #bar span:not(.sp):not(#act):not(#num){display:none}
}
</style>
<script>
/* a swipe moves the deck. A tap does not, so the countdown and the videos keep
   their own buttons. */
(function(){
  let x0=null,y0=null,t0=0;
  addEventListener('touchstart',function(e){
    if(e.touches.length!==1) return;
    x0=e.touches[0].clientX; y0=e.touches[0].clientY; t0=Date.now();
  },{passive:true});
  addEventListener('touchend',function(e){
    if(x0===null) return;
    const q=e.changedTouches[0], dx=q.clientX-x0, dy=q.clientY-y0;
    x0=null;
    if(Date.now()-t0>700) return;
    if(Math.abs(dx)<60 || Math.abs(dx)<Math.abs(dy)*1.6) return;
    (dx<0 ? fwd : back)();
  },{passive:true});
})();
</script>
"""
t = t.replace("</body>", MOBILE + "</body>")

# the artifact viewer wraps the file in its own document, so ship the contents
# only: no doctype, no html/head/body tags and no metas of its own
inner = t[t.index("<title>"):t.rindex("</body>")]
inner = inner.replace("</head>", "").replace("<body>", "")
inner = ('<style>:root{color-scheme:dark}</style>\n'
         '<!-- published from bento.html by tools/build_web.py -->\n' + inner)
assert "<html" not in inner and "<!doctype" not in inner.lower()
(out/"index.html").write_text(inner)

# GitHub Pages serves the repository root, so the root index.html is the talk
# itself: the same light build, as a complete document, with its assets still
# under web/. Opening the site lands on slide 1 with nothing in between.
root = t.replace('"a/', '"web/a/').replace("'a/", "'web/a/")
assert "web/a/" in root and '"a/' not in root and "'a/" not in root
(here/"index.html").write_text(root)

n = len(list(assets.iterdir()))
print("web/index.html %d KB, %d asset files, %.1f MB total"
      % ((out/"index.html").stat().st_size//1024, n,
         sum(f.stat().st_size for f in out.rglob("*"))/1e6))
print("index.html %d KB (the site root)" % ((here/"index.html").stat().st_size//1024))
