"""Builds decisions/open_questions.html: every open decision on the talk, each one
   shown as the slide is now against the slide as it would be."""
import base64, io as _io, pathlib
from PIL import Image

here = pathlib.Path(__file__).parent.parent
QA   = pathlib.Path("/tmp/claude-0/vf/qa")
EXT  = pathlib.Path("/tmp/claude-0/vf")

def img(path, w=860, q=84):
    im = Image.open(path).convert("RGB")
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = _io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

DECK = "https://claude.ai/artifact/J2e37yS5LGp6GGsVcw33GK"
BE   = "https://claude.ai/artifact/6ZN93sv2xpqYoXoH5hYKZb"
MC   = "https://claude.ai/artifact/9SHXuYT5T6tFE5M51CwHqU"
OM   = "https://claude.ai/artifact/269PGNdMr2geYxFNZJZxB7"

CSS = """
  .cmp{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px}
  .cmp.three{grid-template-columns:1fr 1fr 1fr}
  .opt{border:1px solid var(--border);border-radius:12px;overflow:hidden;background:#fff;
    display:flex;flex-direction:column}
  .opt.rec{border-color:var(--green-border);box-shadow:0 0 0 2px var(--green-bg)}
  .opt.now{border-color:#d8d4cf;background:#faf9f7}
  .oh{display:flex;align-items:center;gap:9px;padding:10px 14px;border-bottom:1px solid var(--border);
    font-family:'Rubik',sans-serif;font-weight:600;font-size:.95rem}
  .ok{width:26px;height:26px;border-radius:50%;background:var(--text);color:#fff;display:inline-flex;
    align-items:center;justify-content:center;font-size:.76rem;font-weight:700;flex-shrink:0}
  .opt.rec .ok{background:var(--green)}
  .opt.now .ok{background:#9a948c}
  .oh .tag{margin-right:auto;font-size:.7rem;font-weight:600;padding:2px 9px;border-radius:20px;
    background:var(--green-bg);color:var(--green);border:1px solid var(--green-border)}
  .opt img{display:block;width:100%;height:auto;background:#fff}
  .ob{padding:12px 15px;font-size:.9rem;color:var(--text-secondary);line-height:1.6}
  .ob:last-child{margin-top:auto}
  .shot{display:block;width:100%;height:auto;border-radius:10px;border:1px solid var(--border);
    margin-top:12px}
  .ask{background:#fff;border:1px solid var(--border);border-right:4px solid var(--text);
    border-radius:0 12px 12px 0;padding:12px 16px;margin:16px 0 0;font-weight:600;font-size:.97rem}
  .qhead{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:6px}
  .qhead .card-title{margin-bottom:0}
  .lineopt{display:flex;flex-direction:column;gap:10px;margin-top:14px}
  .lineopt .lo{border:1px solid var(--border);border-radius:12px;overflow:hidden;background:#fff}
  .lineopt .lo .oh{font-size:.9rem;font-weight:500;color:var(--text-secondary)}
  .lineopt .lo.rec{border-color:var(--green-border);box-shadow:0 0 0 2px var(--green-bg)}
  .lineopt .lo img{display:block;width:100%;height:auto}
  @media(max-width:760px){.cmp,.cmp.three{grid-template-columns:1fr}}
"""

def lineopt(n, note, path, rec=False):
    return ('<div class="lo%s"><div class="oh"><span class="ok">%d</span>%s%s</div>'
            '<img src="%s" alt=""></div>') % (
        " rec" if rec else "", n, note,
        '<span class="tag">ההמלצה שלי</span>' if rec else "", img(path, 820))

def opt(kind, k, title, body, image=None, tag=None):
    t = '<span class="tag">%s</span>' % tag if tag else ''
    im = '<img src="%s" alt="">' % image if image else ''
    return ('<div class="opt %s"><div class="oh"><span class="ok">%s</span>%s%s</div>%s'
            '<div class="ob">%s</div></div>') % (kind, k, title, t, im, body)

# ----------------------------------------------------------------- decisions
D = []

D.append(("1", "תווית מטלת הזיכרון בדיאגרמת ה-transfer",
  '<span class="badge badge-red">עובדתי</span>',
  """<p>זאת ההכרעה היחידה ברשימה שהיא לא עניין של טעם. בדיאגרמה שחוזרת בשקפים 6, 8, 9,
  15 ו-35, הדומיין Memory search ממופה ל-<strong>Animals Task</strong>. אבל הראיה שעליה
  הדיאגרמה נשענת, החץ הירוק עם הווי, היא Hills, Todd ו-Goldstone, ושם המטלה השנייה
  הייתה חיפוש מילים בתוך אשכול אותיות, גם ב-2008 וגם ב-2010. מטלת החיות היא
  Hills, Jones ו-Todd (2012), מחקר אחר לגמרי, בלי שום prime מרחבי.</p>
  <p>כרגע השקופית "What the prime did in the original study" כן אומרת את זה במפורש,
  אבל הדיאגרמה עדיין אומרת Animals. מישהו בוועדה שמכיר את הספרות יראה את הפער.</p>"""
  + '<img class="shot" src="%s" alt="">' % img(QA/"ctx_prime.png", 820)
  + '<div class="cmp">' +
  opt("now","1","כמו היום &middot; Animals Task",
      "הדיאגרמה אומרת Animals, ואתה מסביר בעל פה שזה אותו דומיין במטלה אחרת. "
      "הכי פחות עבודה, והכי חשוף לשאלה מהוועדה.", img(QA/"d2_a.png", 560)) +
  opt("rec","2","מוצע &middot; Word puzzle (letter sets)",
      "הדיאגרמה אומרת בדיוק מה נבדק בספרות, ו-Animals Task נשאר רק ב-Study 3 שבו "
      "הוא באמת רץ. השקופית מגינה על עצמה בלי שתצטרך לומר מילה.",
      img(QA/"d2_b.png", 560), "ההמלצה שלי") +
  '</div>'
  + '<div class="ask">מה לרשום בקובייה הסגולה ובדיאגרמה: Animals Task, או Word puzzle?</div>'))

D.append(("2", "שקופית בדיקת המניפולציה: תמונה של Hills, או הנתונים שלך",
  '<span class="badge badge-red">עובדתי</span>',
  """<p>השקופית הזאת מציגה שני מסלולים, אחד לכל תנאי. המסלולים האלה הם
  <strong>האיור מתוך המאמר של Hills, Todd ו-Goldstone, איור 1b</strong>, לא נתונים שלך.
  עד היום הייתה מתחתם שורה שאמרה את זה, וביקשת להוריד אותה. בלי השורה הזאת השקופית
  נקראת כאילו אלה הנתונים של המחקר שלך, וזה בדיוק מה שאסור שיקרה בוועדה.</p>
  <p>יש פתרון שגם מוריד את הבעיה וגם משפר את השקופית: בניתי ממש מההקלטות שלך
  מ-29 בדצמבר גרסה שמציירת את המסלול האמיתי של משתתף אחד בכל תנאי, עם שני המדדים
  של המאמר המקורי (זווית הפנייה והשטח שנסרק) מתחת לכל ארנה.</p>"""
  + '<div class="cmp">' +
  opt("now","1","כמו היום &middot; איור של Hills, בלי קרדיט",
      "שתי תמונות סרוקות מהמאמר. אין שורת מקור, אז הקהל מניח שאלה הנתונים שלך.",
      img(QA/"d4_now.png", 560)) +
  opt("rec","2","מוצע &middot; המסלולים שלך, מצוירים",
      "אותה שקופית, אבל כל נקודה היא דגימה אמיתית מהלוג שלך. אין בעיית קרדיט, "
      "והמספרים של המאמר יושבים לצד הארנה שלך כהשוואה.",
      img(QA/"d4_opt0.png", 560), "ההמלצה שלי") +
  '</div>'
  + '<div class="ask">להחליף לגרסה שמבוססת על הנתונים שלך, ואם כן, כהה או בהירה? '
    'שתי הגרסאות נמצאות בארטיפקט Manipulation Check Three Ways.</div>'))

D.append(("3", "זוג הכותרות ב-Study 2",
  '<span class="badge badge-blue">ניסוח</span>',
  """<p>ביקשת שאציע שתי אופציות במקום Their Method ו-Our Method. הטמעתי את זוג א' כדי
  שתראה אותו חי במצגת. ההבדל בין הזוגות הוא לא אסתטי: זוג א' אומר שהם בדקו משתנה אחד,
  וזוג ב' אומר שהם בדקו ממוצעים על כל הסשן. לפי המאמר שלהם המדדים הם משקל קשת ממוצע,
  אורך מסלול ממוצע ומקדם צבירה ממוצע, כלומר שלושה מדדים, אבל כולם ממוצעים על הסשן
  כולו, ולכן אף אחד מהם לא יכול לראות מתי מישהו החליף. זה הפער האמיתי, וזוג ב' מתאר
  אותו נכון.</p>"""
  + '<div class="cmp">' +
  opt("now","א","One Measure / Four Measures",
      "חד, קליט, והטיעון נמצא בכותרת עצמה. מי שמכיר את המאמר שלהם עשוי לתקן אותך: "
      "הם מדדו שלושה דברים, לא אחד.",
      img(QA/"d1_a_their.png", 520) ) +
  opt("rec","ב","Session Averages / Visit by Visit",
      "פחות דרמטי, אבל מדויק לחלוטין ובדיוק אותו ניגוד: הם סיכמו את כל הסשן במספר, "
      "אנחנו תייגנו כל ביקור בדף.",
      img(QA/"d1_b_their.png", 520), "ההמלצה שלי") +
  '</div>'
  + '<div class="cmp">' +
  opt("now","א","Four Measures","השקופית שלך, בזוג א'.", img(QA/"d1_a_our.png", 520)) +
  opt("rec","ב","Visit by Visit","השקופית שלך, בזוג ב'.", img(QA/"d1_b_our.png", 520)) +
  '</div>'
  + '<div class="ask">זוג א' + "'" + ' או זוג ב' + "'" + '? ההחלפה היא דקה.</div>'))

D.append(("4", "שקף הכלכלה ההתנהגותית: שלוש גרסאות",
  '<span class="badge badge-blue">עיצוב</span>',
  """<p>השקף החדש שביקשת, אחרי Study 4 ולפני התודה. שלוש הגרסאות אומרות את אותו דבר,
  הסופר עשה מניפולציה כדי לשנות את ההתנהגות שלך, ונבדלות במה שהן מראות. כולן חיות
  בארטיפקט נפרד, לא צילומי מסך.</p>"""
  + '<div class="cmp three">' +
  opt("rec","A","המעבר כזירה",
      "הסופר מצויר מלמעלה בשפה של ההרצאה עצמה: קו כחול שמתפתל בין המדפים זה explore, "
      "קשר כתום ליד דוכן הגבינות זה exploit. אין צורך בתמונת AI בכלל.",
      img(EXT/"be0.png", 540), "ההמלצה שלי") +
  opt("","B","שתי שאלות",
      "תמונה אחת באמצע ושני כרטיסים: הכלכלה ההתנהגותית שופטת את הבחירה, "
      "הקוגניציה שואלת מה ייצר אותה. הכרטיס שלך שחור.",
      img(EXT/"be1.png", 540)) +
  opt("","C","שלושה פריימים",
      "נכנסת, המוזיקה מתחילה, הסל משתנה, ומתחת Environment, Search process, Choice. "
      "צריך שלוש תמונות AI.",
      img(EXT/"be2.png", 540)) +
  '</div>'
  + '<div class="ask">A, B או C? ואם B או C, תריץ את הפרומפט בג' + "'" + 'מיני ושלח לי את התמונות.</div>'))

D.append(("5", "המשפט המשולב בשקף Study 3",
  '<span class="badge badge-blue">ניסוח</span>',
  """<p>ביקשת שאשלב את "100 participants" לתוך הגלולה של order swapped for half the sample.
  הטמעתי את אפשרות 1. הנה ארבע הנוסחאות, כל אחת מצולמת מהשקופית עצמה כדי שתראה איך
  היא יושבת ברוחב.</p>"""
  + '<div class="lineopt">'
  + lineopt(1, "קצר, ושומר על שתי העובדות", QA/"d5_0.png", True)
  + lineopt(2, "משפט אחד זורם, בלי נקודה מפרידה", QA/"d5_1.png")
  + lineopt(3, "מוסיף איזו מטלה פותחת, אבל גולש מהגלולה", QA/"d5_2.png")
  + lineopt(4, "הכי קרוב למקור, וחוזר על המילה sample", QA/"d5_3.png")
  + '</div>'
  + """<div class="callout info">הראשונה היא ההמלצה שלי והיא מה שנמצא עכשיו במצגת.
  היא קצרה, היא שומרת על שתי העובדות, והיא לא חוזרת על המילה sample שכבר נאמרת
  במספר עצמו. השלישית היא היחידה שמוסיפה מידע חדש, איזו מטלה פותחת, אבל היא גם
  הארוכה ביותר ודוחקת את החצים המקווקווים.</div>"""
  + '<div class="ask">1, 2, 3 או 4?</div>'))

D.append(("6", "מקור הנתונים המרחביים",
  '<span class="badge badge-blue">נתונים</span>',
  """<p>כל ההנפשות והארנות שמבוססות על הליכה אמיתית במצגת לקוחות מלוגים של
  NetLogo מ-29 בדצמבר 2025. ככל שאני מבין, אלה הקלטות פיילוט ולא בהכרח משתתף
  מהמדגם של Study 1. בריפו <code>thesis-spatial-cfg</code> אין תרשימי מסלול,
  וכל קבצי הנתונים שם הם מצביעי git-lfs שלא הורדו, אז לא יכולתי לבדוק בעצמי.</p>
  <div class="callout warn">אם אחת מהשקופיות האלה תוצג כ"משתתף מהמחקר", צריך שזה
  יהיה נכון. אם זה פיילוט, או שנכתוב את זה, או שתריץ <code>git lfs pull</code>
  ואני מחליף למשתתף אמיתי מ-Study 1.</div>"""
  + '<div class="ask">להשאיר את הפיילוט ולציין את זה, או להריץ git lfs pull ולהחליף?</div>'))

D.append(("7", "הדיוקנאות החסרים",
  '<span class="badge badge-blue">עיצוב</span>',
  """<p>לפיטר, טיילר, יובל ויועד יש תמונות במצגת. לקינרת ולך אין, ולכן בכל מקום
  שבו אתם מופיעים יש צללית אפורה במקום פנים. בשקף התודה אתם מופיעים רק בשמות,
  בלי תמונה בכלל.</p>"""
  + '<img class="shot" src="%s" alt="">' % img(QA/"d7_now.png", 820)
  + '<div class="ask">לשלוח לי שתי תמונות פורטרט, שלך ושל קינרת, ואני מכניס אותן '
    'באותו טיפול של השאר?</div>'))

# ----------------------------------------------------------------- my own notes
RECS = [
 ("קצב", """36 שקפים לשלושים דקות הם חמישים שניות לשקף. חלק מהשקפים שלך הם
  שקפי נשימה של משפט אחד וזה בסדר, אבל קיר ה-EDA, שלושת שקפי Study 1 הרצופים
  ושקף שתי הקריאות הם שקפים שדורשים דקה וחצי כל אחד. הייתי מסמן שלושה או ארבעה
  שקפים כ"אופציונליים" מראש, כדי שתדע מה לדלג עליו אם אתה בפיגור, במקום לגלות
  את זה על הבמה."""),
 ("הטענה בשקף 9", """"One of the three already has evidence" עם וי ירוק על
  Memory search. אם מקבלים את ההכרעה הראשונה ברשימה הזאת, הניסוח המדויק הוא
  שלדומיין אחד יש ראיה, בשתי דגימות קטנות, ובמטלה אחת מסוימת. הייתי מוסיף את
  המילים "twice, in small samples" לכותרת עצמה ולא רק בשורה התחתונה, כי זה
  בדיוק מה שמצדיק את Study 4."""),
 ("הניסוח של התוצאה האפסית", """"The manipulation worked. The transfer did not
  appear." זה ניסוח טוב ואמיץ. הייתי מוסיף מיד אחריו, בשקף שתי הקריאות, משפט
  אחד שאומר מה היה משכנע אותך שהאפס אמיתי. ועדה אוהבת לראות שהחוקר יודע מה
  היה מפריך אותו, וזה גם מכין את הקרקע ל-Study 4."""),
 ("ניווט", """אין במצגת מפת דרכים. בהרצאה של שלושים דקות עם ארבעה מחקרים,
  שקף אחד בתחילת כל Study שמראה איפה אנחנו ברצף עוזר לקהל מאוד. יש לך כבר את
  הדיאגרמה של שלושת החצים, אפשר להשתמש בה בתור המפה הזאת ולהדגיש כל פעם
  את החץ הרלוונטי, וזה כבר קורה חלקית."""),
 ("גיבוי", """ההנפשות ב-5 ו-3 וסרטוני המשימה תלויים בדפדפן. הייתי מייצא
  גרסת PDF סטטית לפני הדיון, כגיבוי, וגם כדי שתוכל לשלוח אותה למי שלא יפתח
  קישור."""),
]

CARDS = "\n".join(
  '<div class="card"><div class="qhead"><div class="card-title">%s. %s</div>%s</div>%s</div>'
  % (n, t, badge, body) for n, t, badge, body in D)

RECCARDS = "\n".join(
  '<div class="card"><div class="card-title">%s</div><p>%s</p></div>' % (t, b)
  for t, b in RECS)

HTML = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>הרצאת התיזה &mdash; הכרעות פתוחות</title>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;700;900&family=Rubik:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
  :root{
    --bg:#fafaf9; --card:#ffffff; --text:#1a1a1a; --text-secondary:#5a5a5a;
    --border:#e8e5e1; --shadow:0 1px 3px rgba(0,0,0,0.06),0 1px 2px rgba(0,0,0,0.04);
    --shadow-lg:0 4px 16px rgba(0,0,0,0.08); --radius:12px;
    --green:#166534; --green-bg:#dcfce7; --green-border:#86efac;
    --yellow:#854d0e; --yellow-bg:#fef9c3; --yellow-border:#fde047;
    --red:#991b1b; --red-bg:#fee2e2; --red-border:#fca5a5;
    --blue:#1e40af; --blue-bg:#dbeafe; --blue-border:#93c5fd;
  }
  *{margin:0;padding:0;box-sizing:border-box}
  body{font-family:'Heebo',sans-serif;background:var(--bg);color:var(--text);line-height:1.7}
  nav{position:sticky;top:0;z-index:100;background:rgba(250,250,249,0.95);
    backdrop-filter:blur(8px);border-bottom:1px solid var(--border);padding:0 24px}
  .nav-inner{max-width:980px;margin:0 auto;display:flex;align-items:center;gap:4px;
    overflow-x:auto;padding:10px 0;scrollbar-width:none}
  .nav-inner::-webkit-scrollbar{display:none}
  .nav-inner a{text-decoration:none;font-size:.82rem;font-weight:500;color:var(--text-secondary);
    white-space:nowrap;padding:5px 12px;border-radius:20px;transition:background .15s,color .15s}
  .nav-inner a:hover{background:#f0eee9;color:var(--text)}
  .nav-sep{color:var(--border);font-size:.85rem;user-select:none}
  .page-body{padding:40px 24px 80px}
  .container{max-width:980px;margin:0 auto}
  header{text-align:center;margin-bottom:56px;padding-bottom:40px;border-bottom:2px solid var(--border)}
  header h1{font-family:'Rubik',sans-serif;font-size:2.2rem;font-weight:700;margin-bottom:10px;
    letter-spacing:-.5px}
  header .subtitle{font-size:1rem;color:var(--text-secondary);font-weight:300}
  .section{margin-bottom:64px}
  .section-heading{font-family:'Rubik',sans-serif;font-size:1.45rem;font-weight:700;
    margin-bottom:20px;padding-bottom:10px;border-bottom:2px solid var(--border);
    display:flex;align-items:center;gap:10px}
  .section-num{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;
    border-radius:50%;background:var(--text);color:#fff;font-size:.85rem;font-weight:700;flex-shrink:0}
  .card{background:var(--card);border-radius:var(--radius);box-shadow:var(--shadow);
    padding:24px 28px;margin-bottom:16px;border:1px solid var(--border)}
  .card:hover{box-shadow:var(--shadow-lg)}
  .card-title{font-family:'Rubik',sans-serif;font-size:1.05rem;font-weight:600;margin-bottom:12px}
  .card p{color:var(--text-secondary);margin-bottom:8px;font-size:.95rem}
  .card p:last-child{margin-bottom:0}
  .card ul{margin:8px 0 0 0;padding-right:20px;color:var(--text-secondary);font-size:.95rem}
  .card ul li{margin-bottom:6px}
  .card strong{color:var(--text)}
  code{direction:ltr;display:inline-block;background:#f4f3f1;border:1px solid var(--border);
    border-radius:6px;padding:1px 7px;font-family:'Courier New',Courier,monospace;
    font-size:.86em;color:var(--text)}
  .callout{background:#f4f3f1;border-right:4px solid var(--border);
    border-radius:0 var(--radius) var(--radius) 0;padding:14px 18px;margin:12px 0;
    font-size:.92rem;color:var(--text-secondary)}
  .callout strong{color:var(--text)}
  .callout.info{background:var(--blue-bg);border-right-color:var(--blue-border)}
  .callout.warn{background:var(--yellow-bg);border-right-color:var(--yellow-border)}
  .badge{display:inline-block;font-size:.73rem;font-weight:600;padding:2px 10px;border-radius:20px;
    white-space:nowrap}
  .badge-green{background:var(--green-bg);color:var(--green);border:1px solid var(--green-border)}
  .badge-red{background:var(--red-bg);color:var(--red);border:1px solid var(--red-border)}
  .badge-blue{background:var(--blue-bg);color:var(--blue);border:1px solid var(--blue-border)}
  .bottom-line{background:linear-gradient(135deg,#eff6ff 0%,#dbeafe 100%);
    border:1px solid var(--blue-border);border-radius:var(--radius);padding:24px 28px;margin-bottom:16px}
  .bottom-line .card-title{color:var(--blue)}
  .bottom-line ol{padding-right:22px;color:var(--text)}
  .bottom-line ol li{margin-bottom:10px;font-size:.97rem;line-height:1.65}
  .bottom-line strong{color:var(--text)}
  a.lk{color:var(--blue);text-decoration:none;font-weight:500}
  a.lk:hover{text-decoration:underline}
__CSS__
  @media print{nav{display:none}.card{box-shadow:none}body{background:#fff}}
  @media (max-width:600px){header h1{font-size:1.6rem}.section-heading{font-size:1.2rem}}
</style>
</head>
<body>
<nav><div class="nav-inner">
  <a href="#bottom-line">שורה תחתונה</a><span class="nav-sep">&middot;</span>
  <a href="#context">איפה המצגת עומדת</a><span class="nav-sep">&middot;</span>
  <a href="#decisions">ההכרעות</a><span class="nav-sep">&middot;</span>
  <a href="#recs">המלצות שלי</a><span class="nav-sep">&middot;</span>
  <a href="#caveats">הסתייגויות</a><span class="nav-sep">&middot;</span>
  <a href="#links">קישורים</a>
</div></nav>
<div class="page-body"><div class="container">

<header>
  <h1>הרצאת התיזה &mdash; הכרעות פתוחות</h1>
  <div class="subtitle">שבע הכרעות, כל אחת עם המצב הקיים מול המוצע, 5 בדצמבר 2026</div>
</header>

<section class="section" id="bottom-line">
  <h2 class="section-heading"><span class="section-num">0</span>שורה תחתונה</h2>
  <div class="bottom-line">
    <div class="card-title">מה דורש ממך החלטה</div>
    <ol>
      <li><strong>שתיים מהשבע הן עובדתיות ולא עניין של טעם.</strong> תווית מטלת
      הזיכרון בדיאגרמה, ושקופית בדיקת המניפולציה שמציגה איור של Hills בלי לומר זאת.
      שתיהן חשופות לשאלה מוועדה.</li>
      <li><strong>חמש הן ניסוח ועיצוב.</strong> זוג הכותרות ב-Study 2, שקף הכלכלה
      ההתנהגותית, המשפט המשולב ב-Study 3, מקור הנתונים המרחביים, ושתי התמונות החסרות.</li>
      <li><strong>בכל הכרעה יש המלצה מסומנת בירוק.</strong> אם תענה "ההמלצה שלך"
      על כולן, אני מבצע הכל ומפרסם בבת אחת.</li>
      <li><strong>הוספתי גם חמש הערות משלי</strong> על דברים שלא שאלת עליהם: קצב,
      הניסוח של הטענה בשקף 9, איך להציג את האפס, ניווט וגיבוי.</li>
    </ol>
  </div>
</section>

<section class="section" id="context">
  <h2 class="section-heading"><span class="section-num">1</span>איפה המצגת עומדת</h2>
  <div class="card">
    <p>36 שקפים. היום נוספה שקופית הווידאו של המשימה המרחבית לפני "how it was tested
    before", ולכן המספור זז בפלוס אחד מהשקופית העשירית והלאה.</p>
    <p>מה שנסגר היום: הקוף בקצה המסלולים בשקופית 3, ההנפשה שנעצרת בשקופית 5, ארבע
    הקוביות שנכנסות בלחיצה בשקופית 6, החץ והמקרא בשקופית התשובה, פס ה-Explore/Exploit
    עם שש התגיות מתחת לאיור של Hart, שבע שורות הקרדיט והנתונים שביקשת להוריד, סדר
    Study 2 והכניסה בלחיצה של ארבעת המשתנים, יועד בניסוי השני, ופיטר וטיילר ב-Study 3.</p>
    <p>אין שגיאות JavaScript, אין חריגות חדשות מהתאים, ובדיקת ה-build של הגרסה
    לנייד עוברת עם 36 שקפים.</p>
  </div>
</section>

<section class="section" id="decisions">
  <h2 class="section-heading"><span class="section-num">2</span>ההכרעות</h2>
__CARDS__
</section>

<section class="section" id="recs">
  <h2 class="section-heading"><span class="section-num">3</span>המלצות שלי, מעבר למה ששאלת</h2>
__RECS__
</section>

<section class="section" id="caveats">
  <h2 class="section-heading"><span class="section-num">4</span>הסתייגויות</h2>
  <div class="callout warn">
    <ul style="margin-right:18px;">
      <li><strong>המדדים של Kedrick</strong>: התיאור שלהם כאן (משקל קשת ממוצע, אורך
      מסלול ממוצע, מקדם צבירה ממוצע) מבוסס על קריאה של המאמר, לא על דיון איתם. אם יש
      לך את המאמר פתוח, שווה לאמת לפני שהכותרת אומרת משהו על מה הם מדדו.</li>
      <li><strong>29 בדצמבר</strong>: אני מניח שאלה הקלטות פיילוט, כי לא הצלחתי לפתוח
      את קבצי ה-lfs. אם אלה כן משתתפים מהמדגם, הכרעה 6 מתבטלת.</li>
      <li><strong>הצילומים כאן</strong> נלקחו מהמצגת החיה אחרי השינויים של היום.
      גרסאות ה"מוצע" צולמו בהחלפת טקסט בדפדפן, כלומר הן מדויקות לטיפוגרפיה אבל
      לא נשמרו במצגת עצמה.</li>
    </ul>
  </div>
</section>

<section class="section" id="links">
  <h2 class="section-heading"><span class="section-num">5</span>קישורים</h2>
  <div class="card">
    <ul>
      <li><a class="lk" href="__DECK__">המצגת עצמה</a>, 36 שקפים</li>
      <li><a class="lk" href="__BE__">שקף הכלכלה ההתנהגותית</a>, שלוש הגרסאות של הכרעה 4</li>
      <li><a class="lk" href="__MC__">Manipulation Check Three Ways</a>, הגרסאות של הכרעה 2</li>
      <li><a class="lk" href="__OM__">Our Method Options</a>, הרקע להכרעה 3</li>
    </ul>
  </div>
</section>

</div></div>
</body>
</html>
"""

out = (HTML.replace("__CSS__", CSS).replace("__CARDS__", CARDS).replace("__RECS__", RECCARDS)
          .replace("__DECK__", DECK).replace("__BE__", BE).replace("__MC__", MC)
          .replace("__OM__", OM))
p = here/"decisions/open_questions.html"
p.write_text(out, encoding="utf-8")
print(p, p.stat().st_size//1024, "KB")
