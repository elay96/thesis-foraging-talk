"""Builds decisions/contact_sheet.html: all 40 slides as thumbnails, in the new
   order, grouped by the act the map slides mark out."""
import base64, io as _io, json, pathlib
from PIL import Image

here = pathlib.Path(__file__).parent.parent
CS   = pathlib.Path("/tmp/claude-0/vf/cs")
acts = json.loads((CS/"acts.json").read_text())

def img(path, w=440, q=78):
    im = Image.open(path).convert("RGB")
    im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    b = _io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

# the map slides mark the act boundaries
MARK = [i for i,a in enumerate(acts) if a.startswith("map ")]
BOUND = [0] + MARK + [len(acts)]
NAMES = ["Background", "Study 1 · Creativity", "Study 2 · Information",
         "What is next"]
# the fourth map opens act 4; acts 4 and 5 are not separated by a map
GROUPS = []
GROUPS.append((NAMES[0], 0, MARK[0]))
GROUPS.append((NAMES[1], MARK[0], MARK[1]))
GROUPS.append((NAMES[2], MARK[1], MARK[2]))
GROUPS.append((NAMES[3] + " + Implications", MARK[2], len(acts)))

NOTE = {}

def tile(i):
    n = i + 1
    cls = "t"
    if acts[i].startswith("map "): cls += " map"
    note = ('<div class="note">%s</div>' % NOTE[n]) if n in NOTE else ""
    return ('<figure class="%s"><img src="%s" alt="" loading="lazy">'
            '<figcaption><b>%d</b><span>%s</span></figcaption>%s</figure>'
            % (cls, img(CS/("%02d.png" % n)), n, acts[i], note))

BODY = ""
for name, a, b in GROUPS:
    BODY += ('<section class="section"><h2 class="section-heading">'
             '<span class="section-num">%d</span>%s'
             '<span class="cnt">%d שקפים</span></h2>'
             '<div class="grid">%s</div></section>'
             % (GROUPS.index((name,a,b))+1, name, b-a,
                "".join(tile(i) for i in range(a, b))))

HTML = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>כל המצגת, אחרי הסידור</title>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;700;900&family=Rubik:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root{--bg:#fafaf9;--card:#fff;--text:#1a1a1a;--text-secondary:#5a5a5a;
    --border:#e8e5e1;--radius:12px;--blue:#1e40af;--blue-bg:#dbeafe;--blue-border:#93c5fd;
    --red:#991b1b;--red-bg:#fee2e2;--red-border:#fca5a5;
    --yellow:#854d0e;--yellow-bg:#fef9c3;--yellow-border:#fde047}
  *{margin:0;padding:0;box-sizing:border-box}
  body{font-family:'Heebo',sans-serif;background:var(--bg);color:var(--text);line-height:1.7}
  nav{position:sticky;top:0;z-index:100;background:rgba(250,250,249,.95);
    backdrop-filter:blur(8px);border-bottom:1px solid var(--border);padding:0 24px}
  .nav-inner{max-width:1240px;margin:0 auto;display:flex;align-items:center;gap:4px;
    overflow-x:auto;padding:10px 0;scrollbar-width:none}
  .nav-inner a{text-decoration:none;font-size:.82rem;font-weight:500;
    color:var(--text-secondary);white-space:nowrap;padding:5px 12px;border-radius:20px}
  .nav-inner a:hover{background:#f0eee9;color:var(--text)}
  .nav-sep{color:var(--border);font-size:.85rem}
  .page-body{padding:36px 24px 80px}
  .container{max-width:1240px;margin:0 auto}
  header{text-align:center;margin-bottom:44px;padding-bottom:30px;
    border-bottom:2px solid var(--border)}
  header h1{font-family:'Rubik',sans-serif;font-size:2.1rem;font-weight:700;
    margin-bottom:8px;letter-spacing:-.5px}
  header .subtitle{font-size:1rem;color:var(--text-secondary);font-weight:300}
  .section{margin-bottom:52px}
  .section-heading{font-family:'Rubik',sans-serif;font-size:1.3rem;font-weight:700;
    margin-bottom:18px;padding-bottom:10px;border-bottom:2px solid var(--border);
    display:flex;align-items:center;gap:10px}
  .section-num{display:inline-flex;align-items:center;justify-content:center;width:28px;
    height:28px;border-radius:50%;background:var(--text);color:#fff;font-size:.8rem;
    font-weight:700;flex-shrink:0}
  .cnt{margin-right:auto;font-size:.82rem;font-weight:400;color:var(--text-secondary)}
  /* the deck is in English, so the slides read left to right even on an RTL page */
  .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(248px,1fr));gap:16px;
    direction:ltr}
  figure.t{margin:0;background:#fff;border:1px solid var(--border);border-radius:10px;
    overflow:hidden}
  figure.t img{display:block;width:100%;height:auto;background:#fff}
  figure.t figcaption{display:flex;align-items:baseline;gap:8px;padding:8px 11px;
    font-size:.8rem;color:var(--text-secondary);border-top:1px solid var(--border)}
  figure.t figcaption b{font-family:'Rubik',sans-serif;color:var(--text);font-size:.84rem}
  figure.t figcaption span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;
    direction:ltr;text-align:left;flex:1}
  figure.t .note{padding:6px 11px;font-size:.73rem;font-weight:600;direction:rtl;
    text-align:right}
  figure.t.cut{border-color:var(--red-border);box-shadow:0 0 0 2px var(--red-bg)}
  figure.t.cut .note{background:var(--red-bg);color:var(--red)}
  figure.t.warn{border-color:var(--yellow-border);box-shadow:0 0 0 2px var(--yellow-bg)}
  figure.t.warn .note{background:var(--yellow-bg);color:var(--yellow)}
  figure.t.map{border-color:var(--blue-border);box-shadow:0 0 0 2px var(--blue-bg)}
  .bottom-line{background:linear-gradient(135deg,#eff6ff 0%,#dbeafe 100%);
    border:1px solid var(--blue-border);border-radius:var(--radius);padding:22px 26px;
    margin-bottom:44px}
  .bottom-line b{color:var(--blue)}
  .bottom-line ul{margin:10px 22px 0 0;font-size:.95rem}
  .bottom-line li{margin-bottom:7px}
  a.lk{color:var(--blue);text-decoration:none;font-weight:500}
</style>
</head>
<body>
<nav><div class="nav-inner">
  <a href="#s1">Background</a><span class="nav-sep">&middot;</span>
  <a href="#s2">Study 1</a><span class="nav-sep">&middot;</span>
  <a href="#s3">Study 2</a><span class="nav-sep">&middot;</span>
  <a href="#s4">What is next</a>
</div></nav>
<div class="page-body"><div class="container">
<header>
  <h1>כל המצגת, אחרי הסידור</h1>
  <div class="subtitle">38 שקפים, בסדר החדש, מקובצים לפי הפרקים שהמפה מסמנת</div>
</header>
<div class="bottom-line">
  <b>איך לקרוא את הדף</b>
  <ul>
    <li>מסגרת כחולה היא שקף מפה, כלומר תחילת פרק.</li>
    <li>שלושת השקפים שסומנו באדום נמחקו, והמשפטים שלהם עברו לשקפים הסמוכים.</li>
    <li>שתי המסקנות עברו לאחרי שקף המפה הרביעי.</li>
    <li>כל שקף נושא עכשיו את מספרו בפינה הימנית התחתונה.</li>
  </ul>
</div>
__BODY__
<div style="margin-top:10px"><a class="lk" href="__DECK__">המצגת עצמה</a></div>
</div></div>
</body>
</html>
"""
BODY = (BODY.replace('<section class="section">', '<section class="section" id="s1">', 1))
for k in (2,3,4):
    BODY = BODY.replace('<section class="section">', '<section class="section" id="s%d">'%k, 1)
out = HTML.replace("__BODY__", BODY).replace(
      "__DECK__", "https://claude.ai/artifact/PudFucZKz1ugp9axh8ESJ1")
p = here/"decisions/contact_sheet.html"
p.write_text(out, encoding="utf-8")
print(p, p.stat().st_size//1024, "KB")
