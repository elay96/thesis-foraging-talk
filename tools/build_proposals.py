"""Builds decisions/simplify.html: the reorder that was made, drawn, plus the two
   decisions still open, each with the slides themselves."""
import base64, io as _io, pathlib
from PIL import Image

here = pathlib.Path(__file__).parent.parent
PR   = pathlib.Path("/tmp/claude-0/vf/pr")

def img(path, w=820, q=84):
    im = Image.open(path).convert("RGB")
    if im.width > w:
        im = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
    b = _io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

DECK = "https://claude.ai/artifact/PudFucZKz1ugp9axh8ESJ1"

JOBS = {"c":("#7FD6CB","הדימוי"), "q":("#9A7FEA","הדומיינים והשאלה"),
        "t":("#F6C38A","הכלי"),   "e":("#A9CDF6","הראיה הקיימת"),
        "h":("#F3DC45","ההשערה"), "d":("#E3E8EC","התרגיל החי")}

OLD=[("2","the grove","c"),("3","explore and exploit","c"),
     ("4","can search be changed?","t"),("5","clumpy / diffuse","t"),
     ("6","search is everywhere","q"),("7","the question / CESP","q"),
     ("8","the test / hypothesis","h"),
     ("9","what the literature shows","e"),
     ("10","the spatial task, on screen","t"),
     ("11","how it was tested before","e"),
     ("12","search in memory / 30 s","d"),("13","from spatial to internal","d"),
     ("14","how it was tested / answer","e"),("15","what the prime did there","e")]
NEW=[("2","the grove","c"),("3","explore and exploit","c"),
     ("4","search is everywhere","q"),("5","the question / CESP","q"),
     ("6","can search be changed?","t"),("7","clumpy / diffuse","t"),
     ("8","the spatial task, on screen","t"),
     ("9","what the literature shows","e"),("10","how it was tested before","e"),
     ("11","search in memory / 30 s","d"),("12","from spatial to internal","d"),
     ("13","how it was tested / answer","e"),("14","what the prime did there","e"),
     ("15","the test / hypothesis","h")]

def column(rows, title):
    out = '<div class="col"><div class="colh">%s</div>' % title
    for n,t,j in rows:
        out += ('<div class="row" style="background:%s"><span class="n">%s</span>%s</div>'
                % (JOBS[j][0], n, t))
    return out + '</div>'

LEGEND = '<div class="lg">' + "".join(
    '<span><i style="background:%s"></i>%s</span>' % (c, lab)
    for c, lab in JOBS.values()) + '</div>'

def pair(a_img, a_cap, b_img, b_cap):
    return ('<div class="cmp">'
            '<div class="opt now"><div class="oh"><span class="ok">1</span>%s</div>'
            '<img src="%s" alt=""></div>'
            '<div class="opt rec"><div class="oh"><span class="ok">2</span>%s'
            '<span class="tag">המשפט עובר לכאן</span></div><img src="%s" alt=""></div>'
            '</div>') % (a_cap, a_img, b_cap, b_img)

CUTS = [
 ("1", "Can we change the way people search",
  """שקף של שאלה אחת בשורה אחת. השקף שבא מיד אחריו עונה עליה בתמונה, אז הקהל
  שומע את השאלה ורואה את התשובה בתוך שתי שניות. אפשר לשים את המשפט ככותרת של
  Clumpy ו-Diffuse ולחסוך שקף שלם.""",
  pair(img(PR/"cut1.png"), "השקף שיורד", img(PR/"keep1.png"), "השקף שסופג")),
 ("2", "What players find",
  """קטגוריות הצורות של Hart. השקף מסביר את הפרדיגמה שלהם, לא את המחקר שלך,
  ומיד אחריו יש שקף שמראה את שתי הפאזות עם הפס הממוספר, וזה מה שבאמת נדרש
  כדי להבין את המדדים.""",
  pair(img(PR/"cut2.png"), "השקף שיורד", img(PR/"keep2.png"), "השקף שנשאר")),
 ("3", "Why a second study",
  """שקף מעבר של משפט אחד, ושני שקפים אחריו שקף המעבר של Study 2 אומר את אותו
  דבר עם דיאגרמה. אפשר לשים את המשפט כ-say על שקף המעבר עצמו.""",
  pair(img(PR/"cut3.png"), "השקף שיורד", img(PR/"keep3.png"), "השקף שסופג")),
]

CSS = """
  .flow{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:18px}
  .col{min-width:0}
  .colh{font-family:'Rubik',sans-serif;font-weight:600;font-size:1rem;margin-bottom:10px;
    color:var(--text)}
  .row{display:flex;align-items:center;gap:10px;border-radius:10px;padding:9px 14px;
    margin-bottom:6px;font-size:.92rem;color:#13171A;font-weight:500}
  .row .n{display:inline-flex;align-items:center;justify-content:center;min-width:26px;
    height:24px;border-radius:12px;background:rgba(0,0,0,.14);font-size:.78rem;
    font-weight:700}
  .lg{display:flex;flex-wrap:wrap;gap:16px;margin-top:16px;font-size:.86rem;
    color:var(--text-secondary)}
  .lg span{display:flex;align-items:center;gap:7px}
  .lg i{width:16px;height:16px;border-radius:5px;display:inline-block}
  .cmp{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px}
  .opt{border:1px solid var(--border);border-radius:12px;overflow:hidden;background:#fff}
  .opt.rec{border-color:var(--green-border);box-shadow:0 0 0 2px var(--green-bg)}
  .opt.now{border-color:var(--red-border);box-shadow:0 0 0 2px var(--red-bg)}
  .oh{display:flex;align-items:center;gap:9px;padding:10px 14px;
    border-bottom:1px solid var(--border);font-family:'Rubik',sans-serif;
    font-weight:600;font-size:.93rem}
  .ok{width:26px;height:26px;border-radius:50%;background:var(--text);color:#fff;
    display:inline-flex;align-items:center;justify-content:center;font-size:.76rem;
    font-weight:700;flex-shrink:0}
  .opt.rec .ok{background:var(--green)} .opt.now .ok{background:var(--red)}
  .oh .tag{margin-right:auto;font-size:.7rem;font-weight:600;padding:2px 9px;
    border-radius:20px;background:var(--green-bg);color:var(--green);
    border:1px solid var(--green-border)}
  .opt img{display:block;width:100%;height:auto}
  .ask{background:#fff;border:1px solid var(--border);border-right:4px solid var(--text);
    border-radius:0 12px 12px 0;padding:12px 16px;margin-top:16px;font-weight:600;
    font-size:.97rem}
  @media(max-width:760px){.flow,.cmp{grid-template-columns:1fr}}
"""

CUTCARDS = "\n".join(
 '<div class="card"><div class="card-title">%s. %s</div><p>%s</p>%s</div>' % c
 for c in CUTS)

HTML = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>לסדר ולפשט &mdash; מה נעשה ומה נשאר</title>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;700;900&family=Rubik:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root{--bg:#fafaf9;--card:#ffffff;--text:#1a1a1a;--text-secondary:#5a5a5a;
    --border:#e8e5e1;--shadow:0 1px 3px rgba(0,0,0,.06),0 1px 2px rgba(0,0,0,.04);
    --shadow-lg:0 4px 16px rgba(0,0,0,.08);--radius:12px;
    --green:#166534;--green-bg:#dcfce7;--green-border:#86efac;
    --yellow:#854d0e;--yellow-bg:#fef9c3;--yellow-border:#fde047;
    --red:#991b1b;--red-bg:#fee2e2;--red-border:#fca5a5;
    --blue:#1e40af;--blue-bg:#dbeafe;--blue-border:#93c5fd}
  *{margin:0;padding:0;box-sizing:border-box}
  body{font-family:'Heebo',sans-serif;background:var(--bg);color:var(--text);line-height:1.7}
  nav{position:sticky;top:0;z-index:100;background:rgba(250,250,249,.95);
    backdrop-filter:blur(8px);border-bottom:1px solid var(--border);padding:0 24px}
  .nav-inner{max-width:960px;margin:0 auto;display:flex;align-items:center;gap:4px;
    overflow-x:auto;padding:10px 0;scrollbar-width:none}
  .nav-inner::-webkit-scrollbar{display:none}
  .nav-inner a{text-decoration:none;font-size:.82rem;font-weight:500;
    color:var(--text-secondary);white-space:nowrap;padding:5px 12px;border-radius:20px}
  .nav-inner a:hover{background:#f0eee9;color:var(--text)}
  .nav-sep{color:var(--border);font-size:.85rem;user-select:none}
  .page-body{padding:40px 24px 80px}
  .container{max-width:960px;margin:0 auto}
  header{text-align:center;margin-bottom:56px;padding-bottom:40px;
    border-bottom:2px solid var(--border)}
  header h1{font-family:'Rubik',sans-serif;font-size:2.2rem;font-weight:700;
    margin-bottom:10px;letter-spacing:-.5px}
  header .subtitle{font-size:1rem;color:var(--text-secondary);font-weight:300}
  .section{margin-bottom:64px}
  .section-heading{font-family:'Rubik',sans-serif;font-size:1.45rem;font-weight:700;
    margin-bottom:20px;padding-bottom:10px;border-bottom:2px solid var(--border);
    display:flex;align-items:center;gap:10px}
  .section-num{display:inline-flex;align-items:center;justify-content:center;width:30px;
    height:30px;border-radius:50%;background:var(--text);color:#fff;font-size:.85rem;
    font-weight:700;flex-shrink:0}
  .card{background:var(--card);border-radius:var(--radius);box-shadow:var(--shadow);
    padding:24px 28px;margin-bottom:16px;border:1px solid var(--border)}
  .card-title{font-family:'Rubik',sans-serif;font-size:1.05rem;font-weight:600;
    margin-bottom:12px}
  .card p{color:var(--text-secondary);margin-bottom:8px;font-size:.95rem}
  .card p:last-child{margin-bottom:0}
  .card strong{color:var(--text)}
  .callout{background:#f4f3f1;border-right:4px solid var(--border);
    border-radius:0 var(--radius) var(--radius) 0;padding:14px 18px;margin:12px 0;
    font-size:.92rem;color:var(--text-secondary)}
  .callout strong{color:var(--text)}
  .callout.info{background:var(--blue-bg);border-right-color:var(--blue-border)}
  .callout.warn{background:var(--yellow-bg);border-right-color:var(--yellow-border)}
  .bottom-line{background:linear-gradient(135deg,#eff6ff 0%,#dbeafe 100%);
    border:1px solid var(--blue-border);border-radius:var(--radius);padding:24px 28px}
  .bottom-line .card-title{color:var(--blue)}
  .bottom-line ol{padding-right:22px}
  .bottom-line ol li{margin-bottom:10px;font-size:.97rem;line-height:1.65}
  a.lk{color:var(--blue);text-decoration:none;font-weight:500}
__CSS__
</style>
</head>
<body>
<nav><div class="nav-inner">
  <a href="#bl">שורה תחתונה</a><span class="nav-sep">&middot;</span>
  <a href="#flow">הסדר החדש</a><span class="nav-sep">&middot;</span>
  <a href="#cuts">שלושה שקפים למחיקה</a><span class="nav-sep">&middot;</span>
  <a href="#map">גבול הפרק במפה</a><span class="nav-sep">&middot;</span>
  <a href="#keep">מה לא נוגעים בו</a>
</div></nav>
<div class="page-body"><div class="container">

<header>
  <h1>לסדר ולפשט</h1>
  <div class="subtitle">מה כבר שונה, ושתי הכרעות שנשארו, 6 בדצמבר 2026</div>
</header>

<section class="section" id="bl">
  <h2 class="section-heading"><span class="section-num">0</span>שורה תחתונה</h2>
  <div class="bottom-line">
    <div class="card-title">למה זה הרגיש מבולגן</div>
    <ol>
      <li><strong>הפרק הראשון עשה ארבע עבודות ודילג ביניהן ארבע פעמים.</strong>
      זה מה שייצר את התחושה, לא השקפים עצמם. בסעיף 1 אתה רואה את זה בצבעים.</li>
      <li><strong>ההשערה נאמרה לפני הכלי ולפני הראיה.</strong> זה תוקן: היא יורדת
      לסוף הפרק, אחרי שהקהל כבר יודע מהו ה-prime ושמישהו כבר הראה את זה פעם.</li>
      <li><strong>הסדר כבר בוצע, בלי למחוק ובלי להוסיף שקף.</strong> 40 שקפים,
      אותו תוכן, רצף אחר.</li>
      <li><strong>נשארו שתי הכרעות:</strong> שלושה שקפים שאפשר למחוק, וגבול הפרק
      במפה שלא תואם לתוכן.</li>
    </ol>
  </div>
</section>

<section class="section" id="flow">
  <h2 class="section-heading"><span class="section-num">1</span>הסדר החדש, בצבעים</h2>
  <div class="card">
    <p>כל שורה היא שקף, והצבע הוא העבודה שהשקף עושה. בעמודה הימנית, הסדר הקודם:
    הצבעים מתחלפים כל שני שקפים, והקהל נאלץ להחליף מסלול מחשבה שוב ושוב. בעמודה
    השמאלית, הסדר החדש: כל בלוק רץ עד הסוף.</p>
    <div class="flow">__NEWCOL____OLDCOL__</div>
    __LEGEND__
    <div class="callout info">ההפרעה האחת שנשארה מכוונת: התרגיל החי של שלושים
    השניות יושב בתוך בלוק הראיה, בין הקובייה הסגולה לבין הפאנל המלא. זה המקום
    הכי חזק בהרצאה ושם הוא צריך להיות.</div>
  </div>
</section>

<section class="section" id="cuts">
  <h2 class="section-heading"><span class="section-num">2</span>שלושה שקפים למחיקה</h2>
  <div class="card"><p>שלושתם לא נושאים טענה משלהם, ובכל אחד מהם המשפט היחיד
  שחשוב עובר לשקף הסמוך. אם תאשר, המצגת יורדת מ-40 ל-37 ושום דבר לא נעלם.</p></div>
__CUTS__
  <div class="ask">למחוק את שלושתם? או להגיד לי אילו מהם.</div>
</section>

<section class="section" id="map">
  <h2 class="section-heading"><span class="section-num">3</span>גבול הפרק במפה</h2>
  <div class="card">
    <p>המפה מתחלפת רק כששקף מפה מופיע. שקף המפה הרביעי נמצא היום אחרי
    "The manipulation worked, the transfer did not appear" ואחרי שקף שתי הקריאות.
    כלומר שתי דקות שלמות אתה מדבר על המסקנות של שני המחקרים, והמפה עדיין אומרת
    שאתה בתוך Study 2.</p>
    <div class="cmp">
      <div class="opt now"><div class="oh"><span class="ok">1</span>כמו היום</div>
        <img src="__MAPNOW__" alt=""></div>
      <div class="opt rec"><div class="oh"><span class="ok">2</span>מוצע
        <span class="tag">ההמלצה שלי</span></div><img src="__MAPOPT__" alt=""></div>
    </div>
    <p style="margin-top:14px">באפשרות 2 שקף המפה עולה לפני "Where that leaves us",
    והפרק הרביעי נקרא על שם מה שבאמת קורה בו: המסקנות, ואחריהן Study 3 ו-Study 4.
    אפס שקפים חדשים.</p>
  </div>
  <div class="ask">להשאיר "What is next" במקום, או להעביר ל-"Where that leaves us"?</div>
</section>

<section class="section" id="keep">
  <h2 class="section-heading"><span class="section-num">4</span>מה לא הייתי נוגע בו</h2>
  <div class="card">
    <p><strong>התרגיל החי ומכשיר שתי הפעימות.</strong> הקובייה הסגולה שמופיעה,
    התרגיל, ואז אותו שקף עם הפאנל המלא. זה הדבר היחיד בהרצאה שהקהל יזכור
    למחרת.</p>
    <p><strong>קיר ה-EDA.</strong> שש הלחיצות נראות יקרות, אבל זה השקף שעונה מראש
    על "אולי לא חיפשתם מספיק", וזאת השאלה הראשונה שתישאל על תוצאה אפסית.</p>
    <p><strong>הסדר של המסקנות לפני Study 3 ו-4.</strong> שתי הקריאות מובילות
    ישירות לשני המחקרים שעונים עליהן, אחד לכל קריאה. זה כבר מסודר נכון.</p>
    <p><strong>שלושת שקפי המפה.</strong> שלושה שקפים של שלוש שניות כל אחד, ובתמורה
    הקהל יודע תמיד איפה הוא.</p>
  </div>
</section>

<div class="card"><a class="lk" href="__DECK__">המצגת עצמה</a>, 40 שקפים, אחרי הסידור</div>

</div></div>
</body>
</html>
"""

out = (HTML.replace("__CSS__", CSS)
          .replace("__NEWCOL__", column(NEW, "הסדר החדש"))
          .replace("__OLDCOL__", column(OLD, "הסדר הקודם"))
          .replace("__LEGEND__", LEGEND)
          .replace("__CUTS__", CUTCARDS)
          .replace("__MAPNOW__", img(PR/"map_now.png", 560))
          .replace("__MAPOPT__", img(PR/"map_opt.png", 560))
          .replace("__DECK__", DECK))
p = here/"decisions/simplify.html"
p.write_text(out, encoding="utf-8")
print(p, p.stat().st_size//1024, "KB")
