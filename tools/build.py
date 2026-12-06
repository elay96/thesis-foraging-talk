import base64, json, pathlib
here = pathlib.Path(__file__).parent.parent
def b64(p, mime): return "data:%s;base64,%s" % (mime, base64.b64encode((here/p).read_bytes()).decode())
t = (here/"bento.html").read_text()
t = t.replace('<link rel="stylesheet" href="assets/fonts2/embed4.css">',
              "<style>\n" + (here/"assets/fonts2/embed4.css").read_text() + "\n</style>")
t = t.replace("__S1__", (here/"assets/study1_deck.json").read_text())
t = t.replace("__S2__", (here/"assets/study2_deck.json").read_text())
t = t.replace("__OVL__", (here/"assets/overlap.json").read_text())
t = t.replace("__ARENA__", (here/"assets/arena.json").read_text())
t = t.replace("__SFGR__", (here/"assets/sfg_real.json").read_text())
t = t.replace("__SFGX__", (here/"assets/sfg_x.json").read_text())
eda = {m["n"]: b64("assets/eda/%s.jpg" % m["n"], "image/jpeg")
       for m in json.loads((here/"assets/eda/index.json").read_text())}
t = t.replace("__EDA__", json.dumps(eda, separators=(",", ":")))
t = t.replace("__MONKEY__", json.dumps(json.loads((here/"assets/monkey_svg.json").read_text()),
                                       separators=(",",":")))
for key, path, mime in [
    ("__LOGO_BLUE__","assets/logo/technion_blue_trim.png","image/png"),
    ("__F_CLUMPY__","assets/lib/hills_clumpy.png","image/png"),
    ("__F_DIFFUSE__","assets/lib/hills_diffuse.png","image/png"),
    ("__F_CLUMPY_P__","assets/lib/hills_clumpy_panel.png","image/png"),
    ("__F_DIFFUSE_P__","assets/lib/hills_diffuse_panel.png","image/png"),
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
    ("__WTL__","assets/gen/wiki_timeline.jpg","image/jpeg"),
    ("__WT2__","assets/gen/wiki_two.jpg","image/jpeg"),
    ("__WT2M__","assets/gen/wiki_two_mini.jpg","image/jpeg"),
    ("__EMO_FR__","assets/emoji/flag_fr.png","image/png"),
    ("__EMO_NOTE__","assets/emoji/note.png","image/png"),
    ("__BE1__","assets/be/f1.jpg","image/jpeg"),
    ("__BE2__","assets/be/f2.jpg","image/jpeg"),
    ("__BE3__","assets/be/f3.jpg","image/jpeg"),
    ("__VID_C__","assets/gen/clumpy.mp4","video/mp4"),
    ("__VID_D__","assets/gen/diffuse.mp4","video/mp4"),
    ("__LOGO_IU__","assets/logo/iu.png","image/png"),
    ("__LOGO_HAIFA__","assets/logo/haifa.png","image/png"),
    ("__LOGO_HUJI__","assets/logo/huji.png","image/png"),
    ("__LOGO_AU__","assets/logo/aarhus.png","image/png"),
    ("__M_TECH__","assets/logo/m_tech.png","image/png"),
    ("__M_IU__","assets/logo/m_iu.png","image/png"),
    ("__M_HUJI__","assets/logo/m_huji.png","image/png"),
    ("__M_AU__","assets/logo/m_au.png","image/png"),
    ("__WIKISHOT__","assets/lib/wiki_task_shot.png","image/png"),
    ("__K_BOOKS__","assets/kin/books_head_cut.png","image/png"),
    ("__K_FAN__","assets/kin/branch_fan.png","image/png"),
    ("__K_JUMPS__","assets/kin/word_jumps.png","image/png"),
    ("__K_ARENA_C__","assets/kin/arena_clumpy.png","image/png"),
    ("__K_ARENA_D__","assets/kin/arena_diffuse.png","image/png"),
    ("__HT_C__","assets/lib/hills_clumpy_trace.png","image/png"),
    ("__HT_D__","assets/lib/hills_diffuse_trace.png","image/png"),
    ("__BOOK3D__","assets/lib/book3d.png","image/png"),
    ("__P_PETER__","assets/people/final/peter_g.png","image/png"),
    ("__P_TYLER__","assets/people/final/tyler_g.png","image/png"),
    ("__P_YOED__","assets/people/final/yoed_g.png","image/png"),
    ("__P_YUVAL__","assets/people/final/yuval_g.png","image/png"),
    ("__K_CFGVID__","assets/kin/cfg_demo.mp4","video/mp4")]:
    t = t.replace(key, b64(path, mime))
for m in ("__HT_","__BOOK3D__","__P_","__MONKEY__","__ARENA__","__SFGR__","__LOGO","__M_","__K_","__F_","__BANANA","__CANOPY","__CFG__","__CFGPATH__","__SFG","__WIKI__","__KFT__","__WTL__","__WIKISHOT__","__WT2","__EDA__","__OVL__","__VID_","assets/"):
    assert m not in t, "unreplaced "+m
(here/"Grove_Bento.html").write_text(t)
print("Grove_Bento.html", (here/"Grove_Bento.html").stat().st_size//1024, "KB")
