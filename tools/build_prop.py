import base64, json, pathlib
here = pathlib.Path(__file__).parent.parent
def b64(p, mime): return "data:%s;base64,%s" % (mime, base64.b64encode((here/p).read_bytes()).decode())
t = (here/"bento_prop.html").read_text()
t = t.replace('<link rel="stylesheet" href="assets/fonts2/embed4.css">',
              "<style>\n" + (here/"assets/fonts2/embed4.css").read_text() + "\n</style>")
t = t.replace("__S1__", (here/"assets/study1_deck.json").read_text())
t = t.replace("__S2__", (here/"assets/study2_deck.json").read_text())
t = t.replace("__OVL__", (here/"assets/overlap.json").read_text())
eda = {m["n"]: b64("assets/eda/%s.jpg" % m["n"], "image/jpeg")
       for m in json.loads((here/"assets/eda/index.json").read_text())}
t = t.replace("__EDA__", json.dumps(eda, separators=(",", ":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",",":")))
for key, path, mime in [
    ("__LOGO_BLUE__","assets/logo/technion_blue_trim.png","image/png"),
    ("__F_CLUMPY__","assets/lib/hills_clumpy.png","image/png"),
    ("__F_DIFFUSE__","assets/lib/hills_diffuse.png","image/png"),
    ("__BANANA_ONE__","assets/gen/banana_one.png","image/png"),
    ("__BANANA_S1__","assets/gen/banana_s1.png","image/png"),
    ("__BANANA_S2__","assets/gen/banana_s2.png","image/png"),
    ("__BANANA_S3__","assets/gen/banana_s3.png","image/png"),
    ("__BANANA_S4__","assets/gen/banana_s4.png","image/png"),
    ("__MONKEY_TOP__","assets/gen/monkey_east.png","image/png"),
    ("__CANOPY_W__","assets/gen/canopy_wide.jpg","image/jpeg"),
    ("__CANOPY_C__","assets/gen/canopy_clumpy.jpg","image/jpeg"),
    ("__CANOPY_D__","assets/gen/canopy_diffuse.jpg","image/jpeg"),
    ("__CFG__","assets/lib/cfg_strip.jpg","image/jpeg"),
    ("__CFGCAT__","assets/lib/cfg_categories.png","image/png"),
    ("__CFGPATH__","assets/lib/cfg_paths.png","image/png"),
    ("__SFGFLOW__","assets/lib/sfg_flow.jpg","image/jpeg"),
    ("__SFG__","assets/lib/sfg_arena.png","image/png"),
    ("__WIKI__","assets/lib/m6_pages.jpg","image/jpeg"),
    ("__KFT__","assets/gen/kft.png","image/png"),
    ("__POPCORN__","assets/gen/popcorn.png","image/png"),
    ("__LAPTOP__","assets/gen/laptop.png","image/png"),
    ("__NEWSPAPER__","assets/gen/newspaper.png","image/png"),
    ("__WTL__","assets/gen/wiki_timeline.jpg","image/jpeg"),
    ("__VID_C__","assets/gen/clumpy.mp4","video/mp4"),
    ("__VID_D__","assets/gen/diffuse.mp4","video/mp4")]:
    t = t.replace(key, b64(path, mime))
for m in ("__LAPTOP__","__NEWSPAPER__","__POPCORN__","__MONKEY__","__LOGO","__F_","__BANANA","__CANOPY","__CFG__","__CFGPATH__","__SFG","__WIKI__","__KFT__","__WTL__","__EDA__","__OVL__","__VID_","assets/"):
    assert m not in t, "unreplaced "+m
(here/"Grove_Prop.html").write_text(t)
print("Grove_Prop.html", (here/"Grove_Bento.html").stat().st_size//1024, "KB")
