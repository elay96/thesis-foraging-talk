"""Builds decisions/footrule.html: the one rule for the grey cell and the footnote,
   the audit that produced it, and before/after for every slide it touched."""
import base64, io as _io, json, pathlib
from PIL import Image

here = pathlib.Path(__file__).parent.parent
FT   = pathlib.Path("/tmp/claude-0/vf/ft")
GEO  = json.loads((pathlib.Path("/tmp/claude-0/vf/geo.json")).read_text())

def img(path, w=620, q=82):
    im = Image.open(path).convert("RGB")
    im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    b = _io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

CHANGED = {
 9:  ("1792&times;884 פלטה, הערה ב-978",
      "1792&times;952, הערה ב-1026"),
 12: ("1792&times;884 פלטה, הערה ב-978 בשתי שורות",
      "1792&times;952, הערה ב-1026 בשורה אחת"),
 13: ("הערה ב-1022", "הערה ב-1026"),
 26: ("1792&times;884, הערה ב-986", "1792&times;952, הערה ב-1026"),
 27: ("1792&times;864, הערה ב-966", "1792&times;952, הערה ב-1026"),
 28: ("הערה ב-986, חופפת על התא",
      "הערה ב-1026, מתחת לתא"),
 29: ("1792&times;884 בלי הערה כלל", "1792&times;952"),
 36: ("הערה ב-1022", "הערה ב-1026"),
}

def pair(n):
    a, b = CHANGED[n]
    return ('<div class="card"><div class="card-title">%d &middot; %s</div>'
            '<div class="cmp">'
            '<div class="opt now"><div class="oh"><span class="ok">לפני</span>%s</div>'
            '<img src="%s" alt=""></div>'
            '<div class="opt rec"><div class="oh"><span class="ok">אחרי</span>%s</div>'
            '<img src="%s" alt=""></div></div></div>'
           ) % (n, dict((g["n"], g["act"]) for g in GEO)[n], a,
                img(FT/("before_%02d.png" % n)), b, img(FT/("after_%02d.png" % n)))

rows = ""
for g in GEO:
    n = g["n"]
    hs = " / ".join(str(c["h"]) for c in g["cells"])
    ft = ("%d" % g["foot"]["top"]) if g["foot"] else "—"
    bad = n in CHANGED
    exc = (n == 6)
    cls = " bad" if bad else (" exc" if exc else "")
    rows += ('<tr class="%s"><td class="n">%d</td><td class="a">%s</td>'
             '<td>%s</td><td>%s</td><td>%s</td></tr>'
            ) % (cls, n, g["act"], hs, ft,
                 "תוקן" if bad else
                 ("חריג מוסכם" if exc else
                  "תקין"))

HTML = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>כלל אחד לרקע האפור ולהערות השוליים</title>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;700;900&family=Rubik:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root{--bg:#fafaf9;--card:#fff;--text:#1a1a1a;--text-secondary:#5a5a5a;--border:#e8e5e1;
    --shadow:0 1px 3px rgba(0,0,0,.06);--radius:12px;
    --green:#166534;--green-bg:#dcfce7;--green-border:#86efac;
    --yellow:#854d0e;--yellow-bg:#fef9c3;--yellow-border:#fde047;
    --red:#991b1b;--red-bg:#fee2e2;--red-border:#fca5a5;
    --blue:#1e40af;--blue-bg:#dbeafe;--blue-border:#93c5fd}
  *{margin:0;padding:0;box-sizing:border-box}
  body{font-family:'Heebo',sans-serif;background:var(--bg);color:var(--text);line-height:1.7}
  nav{position:sticky;top:0;z-index:100;background:rgba(250,250,249,.95);
    backdrop-filter:blur(8px);border-bottom:1px solid var(--border);padding:0 24px}
  .nav-inner{max-width:1000px;margin:0 auto;display:flex;gap:4px;padding:10px 0;
    overflow-x:auto}
  .nav-inner a{text-decoration:none;font-size:.82rem;font-weight:500;
    color:var(--text-secondary);white-space:nowrap;padding:5px 12px;border-radius:20px}
  .nav-sep{color:var(--border)}
  .page-body{padding:40px 24px 80px}.container{max-width:1000px;margin:0 auto}
  header{text-align:center;margin-bottom:50px;padding-bottom:34px;
    border-bottom:2px solid var(--border)}
  header h1{font-family:'Rubik',sans-serif;font-size:2.1rem;font-weight:700;
    margin-bottom:8px;letter-spacing:-.5px}
  header .subtitle{font-size:1rem;color:var(--text-secondary);font-weight:300}
  .section{margin-bottom:58px}
  .section-heading{font-family:'Rubik',sans-serif;font-size:1.4rem;font-weight:700;
    margin-bottom:18px;padding-bottom:10px;border-bottom:2px solid var(--border);
    display:flex;align-items:center;gap:10px}
  .section-num{display:inline-flex;align-items:center;justify-content:center;width:30px;
    height:30px;border-radius:50%;background:var(--text);color:#fff;font-size:.85rem;
    font-weight:700}
  .card{background:var(--card);border-radius:var(--radius);box-shadow:var(--shadow);
    padding:22px 26px;margin-bottom:16px;border:1px solid var(--border)}
  .card-title{font-family:'Rubik',sans-serif;font-size:1.02rem;font-weight:600;
    margin-bottom:12px}
  .card p{color:var(--text-secondary);font-size:.95rem;margin-bottom:8px}
  .card p:last-child{margin-bottom:0}
  .card strong{color:var(--text)}
  code{direction:ltr;display:inline-block;background:#f4f3f1;border:1px solid var(--border);
    border-radius:6px;padding:1px 7px;font-family:'Courier New',monospace;font-size:.86em}
  .bottom-line{background:linear-gradient(135deg,#eff6ff 0%,#dbeafe 100%);
    border:1px solid var(--blue-border);border-radius:var(--radius);padding:22px 26px}
  .bottom-line .card-title{color:var(--blue)}
  .bottom-line ol{padding-right:22px}.bottom-line li{margin-bottom:9px;font-size:.96rem}
  .cmp{display:grid;grid-template-columns:1fr 1fr;gap:12px}
  .opt{border:1px solid var(--border);border-radius:11px;overflow:hidden;background:#fff}
  .opt.rec{border-color:var(--green-border);box-shadow:0 0 0 2px var(--green-bg)}
  .opt.now{border-color:var(--red-border);box-shadow:0 0 0 2px var(--red-bg)}
  .oh{display:flex;align-items:center;gap:9px;padding:8px 12px;
    border-bottom:1px solid var(--border);font-size:.85rem;color:var(--text-secondary)}
  .ok{font-family:'Rubik',sans-serif;font-weight:700;font-size:.78rem;padding:2px 9px;
    border-radius:20px;background:#f0eee9;color:var(--text)}
  .opt.rec .ok{background:var(--green-bg);color:var(--green)}
  .opt.now .ok{background:var(--red-bg);color:var(--red)}
  .opt img{display:block;width:100%;height:auto}
  table{width:100%;border-collapse:collapse;font-size:.88rem;background:#fff;
    border:1px solid var(--border);border-radius:var(--radius);overflow:hidden}
  th,td{padding:7px 12px;border-bottom:1px solid var(--border);text-align:right}
  th{background:#f4f3f1;font-weight:600;font-size:.82rem;color:var(--text-secondary)}
  td.n{font-family:'Rubik',sans-serif;font-weight:700;width:46px}
  td.a{direction:ltr;text-align:left;color:var(--text-secondary)}
  tr.bad td{background:var(--red-bg)}
  tr.exc td{background:var(--yellow-bg)}
  .rule{display:flex;gap:26px;align-items:flex-start;flex-wrap:wrap}
  .rule .d{flex:1;min-width:280px}
  .diagram{flex:1;min-width:300px;background:#fff;border:1px solid var(--border);
    border-radius:var(--radius);padding:16px}
  .diagram svg{width:100%;height:auto;display:block}
  a.lk{color:var(--blue);text-decoration:none;font-weight:500}
</style>
</head>
<body>
<nav><div class="nav-inner">
  <a href="#bl">שורה תחתונה</a><span class="nav-sep">&middot;</span>
  <a href="#rule">הכלל</a><span class="nav-sep">&middot;</span>
  <a href="#audit">הביקורת</a><span class="nav-sep">&middot;</span>
  <a href="#ba">לפני ואחרי</a>
</div></nav>
<div class="page-body"><div class="container">
<header>
  <h1>כלל אחד לרקע האפור ולהערות השוליים</h1>
  <div class="subtitle">ביקורת על 38 השקפים, הכלל שנגזר ממנה, ושמונה השקפים שתוקנו</div>
</header>

<section class="section" id="bl">
  <h2 class="section-heading"><span class="section-num">0</span>שורה תחתונה</h2>
  <div class="bottom-line">
    <div class="card-title">מה היה ומה יש עכשיו</div>
    <ol>
      <li><strong>היו ארבעה גבהים שונים לרקע האפור</strong> (952, 884, 864) <strong>וארבעה מיקומים שונים להערת השוליים</strong> (966, 978, 986, 1022). שום דבר לא היה שבור, אבל העין קולטת את זה כרעד בין שקף לשקף.</li>
      <li><strong>עכשיו יש כלל אחד:</strong> הרקע האפור הוא תמיד 1792 על 952, והערת שוליים היא תמיד שורה אחת בגובה 1026, באותה שורה שבה יושב מספר השקף.</li>
      <li><strong>שמונה שקפים תוקנו</strong>, וכולם מופיעים כאן בלפני ואחרי.</li>
      <li><strong>חריג מוסכם אחד:</strong> שקף 6, שבו שתי התמונות גבוהות 884 כדי לפנות מקום לשורה האפורה שמתחתן.</li>
    </ol>
  </div>
</section>

<section class="section" id="rule">
  <h2 class="section-heading"><span class="section-num">1</span>הכלל</h2>
  <div class="card">
    <div class="rule">
      <div class="d">
        <p><strong>הרקע האפור.</strong> תמיד <code>1792 &times; 952</code> בנקודה <code>64, 64</code>, כלומר נגמר בגובה 1016. שקף עם שני תאים זה לצד זה מחלק את אותו רוחב, אבל הגובה נשאר 952.</p>
        <p><strong>הערת שוליים.</strong> תמיד שורה אחת, בגובה <code>1026</code>, מ-<code>64</code> משמאל עד <code>190</code> מימין, כך שהיא לא נוגעת במספר השקף.</p>
        <p><strong>מספר השקף.</strong> תמיד <code>1028</code>, צמוד לימין, באותה שורה. השורה התחתונה של הפריים היא לכן שורה אחת: מקור משמאל, מספר מימין.</p>
        <p><strong>המשמעות המעשית.</strong> אם ציטוט לא נכנס בשורה אחת, מקצרים את הציטוט ולא מזיזים את התא. זה קרה בשקף 12 ושם קוצרו שני הציטוטים.</p>
      </div>
      <div class="diagram">
        <svg viewBox="0 0 480 290" style="direction:ltr">
          <rect x="0" y="0" width="480" height="270" rx="8" fill="#fff" stroke="#e8e5e1"/>
          <rect x="16" y="16" width="448" height="238" rx="10" fill="#F4F6F8"/>
          <text x="24" y="276" font-family="Heebo,sans-serif" font-size="11"
            fill="#8A939B">Hills, Todd &amp; Goldstone (2008)</text>
          <text x="456" y="276" text-anchor="end" font-family="Heebo,sans-serif"
            font-size="11" fill="#8A939B">13</text>
          <line x1="16" y1="262" x2="464" y2="262" stroke="#dbeafe" stroke-width="1"/>
          <text x="240" y="140" text-anchor="middle" font-family="Rubik,sans-serif"
            font-size="15" font-weight="600" fill="#9AA3AC">1792 &times; 952</text>
        </svg>
      </div>
    </div>
  </div>
</section>

<section class="section" id="audit">
  <h2 class="section-heading"><span class="section-num">2</span>הביקורת, כל 38 השקפים</h2>
  <div class="card" style="padding:0;overflow:hidden">
    <table>
      <tr><th>#</th><th>השקף</th><th>גובה הרקע</th><th>הערה</th><th>מצב</th></tr>
      __ROWS__
    </table>
  </div>
  <div class="card"><p>אדום הוא שקף שתוקן, צהוב הוא החריג המוסכם. הערכים בטבלה הם של <strong>לפני</strong> התיקון, כדי שתראה מה היה.</p></div>
</section>

<section class="section" id="ba">
  <h2 class="section-heading"><span class="section-num">3</span>לפני ואחרי, שמונה שקפים</h2>
__PAIRS__
</section>

<div class="card"><a class="lk" href="https://claude.ai/artifact/PudFucZKz1ugp9axh8ESJ1">המצגת עצמה</a></div>
</div></div>
</body>
</html>
"""
out = HTML.replace("__ROWS__", rows).replace(
      "__PAIRS__", "\n".join(pair(n) for n in sorted(CHANGED)))
p = here/"decisions/footrule.html"
p.write_text(out, encoding="utf-8")
print(p, p.stat().st_size//1024, "KB")
