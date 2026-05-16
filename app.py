
import streamlit as st
from datetime import datetime

st.set_page_config(page_title="CateringOS — V5 Clean Premium", page_icon="◦", layout="wide", initial_sidebar_state="collapsed")

# ----------------------------
# V5 CLEAN PREMIUM — RTL MOBILE FIRST
# ----------------------------
st.markdown("""
<style>
:root{
  --bg:#07090d;
  --panel:#0d1118;
  --panel2:#111722;
  --line:rgba(255,255,255,.075);
  --line2:rgba(255,255,255,.12);
  --text:#f4f5f7;
  --muted:#9aa3b2;
  --soft:#c8ced8;
  --gold:#d6aa45;
  --gold2:#f0cf7a;
  --green:#2fd47d;
  --red:#ff4d61;
  --shadow:0 22px 60px rgba(0,0,0,.38);
  --radius:28px;
}
*{box-sizing:border-box}
html,body,[class*="css"]{
  direction:rtl;
  text-align:right;
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  background:
    radial-gradient(circle at 12% 0%, rgba(214,170,69,.13), transparent 30%),
    radial-gradient(circle at 100% 8%, rgba(255,255,255,.045), transparent 25%),
    linear-gradient(180deg,#080a0f 0%,#06080c 100%) !important;
  color:var(--text);
}
#MainMenu, footer, header {visibility:hidden;}
.block-container{
  max-width:520px;
  padding:18px 14px 110px!important;
}
[data-testid="stSidebar"]{display:none;}
button, input, textarea, select{font-family:inherit!important}
div[data-testid="stVerticalBlock"]{gap:14px}

/* Hide streamlit deploy/manage visual noise as much as possible */
.stDeployButton{display:none!important}
[data-testid="stDecoration"]{display:none!important}

/* App shell */
.topbar{
  position:sticky; top:0; z-index:20;
  margin:-18px -14px 8px;
  padding:16px 14px 12px;
  backdrop-filter: blur(18px);
  background:linear-gradient(180deg, rgba(7,9,13,.94), rgba(7,9,13,.70));
  border-bottom:1px solid rgba(255,255,255,.04);
}
.navrow{display:flex;align-items:center;justify-content:space-between;gap:12px}
.logo{text-align:center;line-height:1}
.logo .brand{letter-spacing:8px;font-size:19px;font-weight:800}
.logo .sub{letter-spacing:7px;color:var(--gold);font-size:10px;margin-top:8px}
.iconbtn,.statuspill{
  height:48px; min-width:48px; border:1px solid var(--line);
  border-radius:18px; background:rgba(17,23,34,.72);
  display:flex;align-items:center;justify-content:center;
  box-shadow:0 12px 30px rgba(0,0,0,.18);
}
.statuspill{padding:0 13px;gap:8px;color:var(--soft);font-weight:700;font-size:13px}
.dot{width:8px;height:8px;border-radius:50%;background:var(--green);box-shadow:0 0 18px rgba(47,212,125,.8)}

.segment{
  display:flex;gap:8px;overflow-x:auto;padding:6px 0 2px;margin-top:12px;
  scrollbar-width:none;
}
.segment::-webkit-scrollbar{display:none}
.seg{
  white-space:nowrap;border:1px solid var(--line);background:rgba(255,255,255,.035);
  color:var(--muted);padding:10px 14px;border-radius:999px;font-size:13px;font-weight:800;
}
.seg.active{background:rgba(214,170,69,.14);border-color:rgba(214,170,69,.34);color:var(--gold2)}

/* Typography */
.kicker{color:var(--gold);font-size:13px;font-weight:900;margin-top:8px}
.hero-title{font-size:44px;line-height:1.03;font-weight:900;letter-spacing:-1.5px;margin:12px 0 10px}
.hero-title span{color:var(--gold)}
.subtext{color:var(--muted);font-size:16px;line-height:1.65;margin-bottom:16px}
.section-title{font-size:28px;font-weight:900;letter-spacing:-.6px;margin:8px 0 4px}
.caption{font-size:13px;color:var(--muted);line-height:1.45}

/* Cards */
.card{
  background:linear-gradient(180deg, rgba(17,23,34,.96), rgba(10,14,21,.96));
  border:1px solid var(--line);
  border-radius:var(--radius);
  box-shadow:var(--shadow);
  padding:22px;
  position:relative;
  overflow:hidden;
}
.card:before{
  content:"";position:absolute;inset:0;
  background:radial-gradient(circle at 0% 0%, rgba(214,170,69,.07), transparent 35%);
  pointer-events:none;
}
.card > *{position:relative}
.priority{
  border-color:rgba(255,77,97,.28);
  box-shadow:0 22px 70px rgba(255,77,97,.08), var(--shadow);
}
.priority:after{
  content:"";position:absolute;right:auto;left:0;top:0;bottom:0;width:4px;
  background:linear-gradient(180deg,var(--red),rgba(255,77,97,.18));
}
.clean{
  background:rgba(255,255,255,.028);
  border:1px solid var(--line);
  border-radius:22px;
  padding:16px;
}
.row{display:flex;align-items:center;justify-content:space-between;gap:12px}
.stack{display:flex;flex-direction:column;gap:7px}
.big-money{font-size:34px;font-weight:950;color:var(--gold);letter-spacing:-1px}
.name{font-size:31px;font-weight:950;letter-spacing:-.8px}
.meta{font-size:14px;color:var(--muted);line-height:1.5}
.tag{
  display:inline-flex;align-items:center;gap:7px;width:max-content;
  border:1px solid var(--line2);background:rgba(255,255,255,.045);
  padding:8px 12px;border-radius:999px;color:var(--soft);font-size:12px;font-weight:900
}
.tag.red{color:#ffd7dc;border-color:rgba(255,77,97,.34);background:rgba(255,77,97,.10)}
.tag.gold{color:var(--gold2);border-color:rgba(214,170,69,.32);background:rgba(214,170,69,.10)}
.tag.green{color:#caffdf;border-color:rgba(47,212,125,.28);background:rgba(47,212,125,.09)}
.ai-note{
  border:1px solid rgba(47,212,125,.22);
  background:rgba(47,212,125,.075);
  border-radius:20px;
  padding:15px 16px;
  color:#d9ffe8;
  line-height:1.55;
  font-size:15px;
}
.warn-note{
  border:1px solid rgba(214,170,69,.24);
  background:rgba(214,170,69,.08);
  border-radius:20px;
  padding:15px 16px;
  color:#f4e3ba;
  line-height:1.55;
  font-size:15px;
}

/* Buttons */
.btnrow{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.action{
  border:1px solid var(--line2);
  background:rgba(255,255,255,.045);
  border-radius:18px;
  padding:15px 10px;
  text-align:center;
  font-weight:900;
  color:var(--text);
}
.action.primary{
  border-color:rgba(47,212,125,.32);
  background:linear-gradient(180deg,rgba(47,212,125,.16),rgba(47,212,125,.08));
}
.action.gold{
  border-color:rgba(214,170,69,.35);
  background:linear-gradient(180deg,rgba(214,170,69,.16),rgba(214,170,69,.06));
}

/* Metrics */
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.metric{
  min-height:116px;background:rgba(255,255,255,.028);border:1px solid var(--line);
  border-radius:24px;padding:17px;display:flex;flex-direction:column;justify-content:space-between
}
.metric .label{font-weight:900;color:var(--soft);font-size:14px}
.metric .num{font-size:31px;font-weight:950;letter-spacing:-.8px}
.metric .hint{font-size:12px;color:var(--muted)}
.num.gold{color:var(--gold)} .num.green{color:var(--green)} .num.red{color:var(--red)}

/* Lists */
.item{
  display:grid;grid-template-columns:auto 1fr auto;gap:13px;align-items:center;
  padding:15px 0;border-bottom:1px solid rgba(255,255,255,.065)
}
.item:last-child{border-bottom:0}
.avatar{
  width:44px;height:44px;border-radius:16px;background:rgba(255,255,255,.05);
  display:flex;align-items:center;justify-content:center;color:var(--gold);font-weight:900
}
.chev{color:var(--muted);font-size:22px}
.item-title{font-size:17px;font-weight:950}
.item-sub{font-size:13px;color:var(--muted);margin-top:4px}
.score{
  min-width:44px;height:44px;border-radius:15px;display:flex;align-items:center;justify-content:center;
  font-weight:950;border:1px solid var(--line)
}
.score.red{color:#ffd7dc;background:rgba(255,77,97,.11);border-color:rgba(255,77,97,.25)}
.score.gold{color:var(--gold2);background:rgba(214,170,69,.10);border-color:rgba(214,170,69,.25)}
.score.green{color:#d9ffe8;background:rgba(47,212,125,.08);border-color:rgba(47,212,125,.22)}

/* Shopping cards instead of table */
.shop{
  display:grid;gap:10px;margin-top:10px
}
.shopline{
  display:grid;grid-template-columns:auto 1fr auto;gap:12px;align-items:center;
  border:1px solid var(--line);background:rgba(255,255,255,.028);
  border-radius:20px;padding:14px
}
.status{
  width:10px;height:42px;border-radius:99px;background:var(--muted);opacity:.7
}
.status.red{background:var(--red);opacity:1}.status.gold{background:var(--gold);opacity:1}.status.green{background:var(--green);opacity:1}

/* Bottom nav */
.bottom{
  position:fixed;left:50%;transform:translateX(-50%);bottom:10px;z-index:50;
  width:min(500px,calc(100vw - 22px));
  background:rgba(10,14,21,.82);backdrop-filter:blur(22px);
  border:1px solid var(--line2);border-radius:26px;
  padding:9px;display:grid;grid-template-columns:repeat(5,1fr);gap:6px;
  box-shadow:0 18px 60px rgba(0,0,0,.48)
}
.navitem{text-align:center;border-radius:18px;padding:9px 2px;color:var(--muted);font-size:11px;font-weight:900}
.navitem .ico{font-size:18px;display:block;margin-bottom:3px}
.navitem.active{background:rgba(214,170,69,.13);color:var(--gold2)}

hr{border:0;border-top:1px solid rgba(255,255,255,.07);margin:14px 0}
@media (max-width:420px){
  .hero-title{font-size:39px}
  .name{font-size:28px}
  .card{padding:19px}
  .big-money{font-size:31px}
}
</style>
""", unsafe_allow_html=True)

# Data
leads = [
    {"name":"מור ביטון", "event":"חינה", "guests":150, "date":"31.05", "value":"₪8.4K", "status":"ממתינה לתשובה", "urgency":"דחוף היום", "score":"92", "pain":"פחד שלא יהיה מספיק אוכל ושזה ייראה לא מכובד.", "next":"לשלוח תשובה מסודרת: שפע, סדר הגעה, אחריות ביום האירוע."},
    {"name":"דניאל כהן", "event":"בר מצווה", "guests":220, "date":"22.06", "value":"₪12.2K", "status":"צריך חידוד מחיר", "urgency":"חם", "score":"78", "pain":"רוצה להבין אם המחיר כולל הכל.", "next":"לפרק את ההצעה לשלושה סעיפים פשוטים."},
    {"name":"משפחת לוי", "event":"אירוע חברה", "guests":90, "date":"12.06", "value":"₪5.6K", "status":"הצעה נשלחה", "urgency":"מעקב", "score":"64", "pain":"מחפשים ספק אמין בלי כאב ראש.", "next":"מעקב קצר עם שאלה אחת: מה חסר כדי לסגור?"},
]

events = [
    ("31.05", "חינה משפחת ביטון", "150 אורחים", "ממתין לאישור", "red"),
    ("03.06", "טעימות — כהן", "19:30", "מוכן לביצוע", "green"),
    ("12.06", "אירוע חברה", "90 אורחים", "בדיקת מלאי", "gold"),
]

shopping = [
    ("אורז פרסי", "12 ק״ג", "חסר", "red", "לקנות לפני סגירה"),
    ("עגבניות", "18 ק״ג", "הוזמן", "green", "אין פעולה"),
    ("שתייה 1.5L", "30 יח׳", "בדיקה", "gold", "לוודא מחיר"),
    ("בצל יבש", "10 ק״ג", "חסר", "red", "להוסיף להזמנה"),
]

# Header
st.markdown("""
<div class="topbar">
  <div class="navrow">
    <div class="iconbtn">☰</div>
    <div class="logo"><div class="brand">CATERING<span style="color:var(--gold)">OS</span></div><div class="sub">CLEAN PREMIUM</div></div>
    <div class="statuspill">AI מנהל <span class="dot"></span></div>
  </div>
  <div class="segment">
    <div class="seg active">היום</div><div class="seg">לידים</div><div class="seg">אירועים</div><div class="seg">קניות</div><div class="seg">AI</div>
  </div>
</div>
""", unsafe_allow_html=True)

# Home
st.markdown("""
<div class="kicker">מפקד היום</div>
<div class="hero-title">מה דורש טיפול<br><span>ומה מכניס כסף</span></div>
<div class="subtext">מסך אחד שמסדר לך את היום לפי דחיפות, כסף, תאריך והצעד הבא — בלי רעש מיותר.</div>
""", unsafe_allow_html=True)

# Command summary
st.markdown("""
<div class="card priority">
  <div class="row">
    <div class="stack">
      <div class="tag red">דחוף היום</div>
      <div class="name">מור ביטון — חינה</div>
      <div class="meta">150 אורחים · 31.05 · ממתינה לתשובה</div>
    </div>
    <div class="big-money">₪8.4K</div>
  </div>
  <div style="height:14px"></div>
  <div class="warn-note">מה חשוב עכשיו: הלקוחה צריכה ביטחון שהאירוע יהיה מסודר, מכובד ובשפע. לא לדחוף — להרגיע ולסדר לה את ההחלטה.</div>
  <div style="height:10px"></div>
  <div class="ai-note">הצעד הבא: לשלוח תשובה קצרה עם 3 נקודות — שפע, זמני הגעה, ומה כלול במחיר.</div>
  <div class="btnrow">
    <div class="action primary">פתח ליד</div>
    <div class="action gold">המשך טיפול</div>
  </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="grid2">
  <div class="metric"><div class="label">הצעות פתוחות</div><div class="num gold">5</div><div class="hint">₪32.6K פתוח</div></div>
  <div class="metric"><div class="label">לידים חמים</div><div class="num green">8</div><div class="hint">3 דורשים מענה</div></div>
  <div class="metric"><div class="label">אירועים החודש</div><div class="num">7</div><div class="hint">2 דורשים טיפול</div></div>
  <div class="metric"><div class="label">קניות חסרות</div><div class="num red">4</div><div class="hint">לפני אירוע קרוב</div></div>
</div>
""", unsafe_allow_html=True)

# Leads section
st.markdown('<div class="section-title">סדר טיפול בלידים</div><div class="caption">לא לפי מי הגיע ראשון — לפי מי הכי חשוב לטפל בו עכשיו.</div>', unsafe_allow_html=True)
items = ""
for l in leads:
    cls = "red" if "דחוף" in l["urgency"] else ("gold" if l["urgency"]=="חם" else "green")
    items += f"""
    <div class="item">
      <div class="score {cls}">{l['score']}</div>
      <div>
        <div class="item-title">{l['name']} — {l['event']}</div>
        <div class="item-sub">{l['guests']} אורחים · {l['date']} · {l['status']} · {l['value']}</div>
      </div>
      <div class="chev">‹</div>
    </div>
    """
st.markdown(f'<div class="card">{items}</div>', unsafe_allow_html=True)

# Lead profile
st.markdown('<div class="section-title">כרטיס פנייה</div><div class="caption">כל ליד נראה כמו תיק לקוח: נתונים, הבנה, פעולה.</div>', unsafe_allow_html=True)
st.markdown("""
<div class="card">
  <div class="row">
    <div class="stack">
      <div class="tag gold">סיכוי סגירה 92</div>
      <div class="name">מור ביטון</div>
      <div class="meta">חינה · 150 אורחים · פתח תקווה · 31.05</div>
    </div>
    <div class="big-money">₪8.4K</div>
  </div>
  <hr>
  <div class="grid2">
    <div class="clean"><div class="caption">מה חשוב לה</div><b>שפע, סדר, נראות מכובדת</b></div>
    <div class="clean"><div class="caption">מה חסר לסגירה</div><b>אישור מחיר ותכולה</b></div>
  </div>
  <div style="height:12px"></div>
  <div class="ai-note">ניסוח מומלץ: “מור, כדי שתהיי רגועה — ההצעה כוללת כמות שמותאמת ל־150 איש, הגעה מסודרת לפני האירוע, ופירוט ברור של מה כלול.”</div>
  <div class="btnrow">
    <div class="action primary">שלח תשובה</div>
    <div class="action">ערוך לפני שליחה</div>
  </div>
</div>
""", unsafe_allow_html=True)

# AI screen
st.markdown('<div class="section-title">AI מנהל שיחה</div><div class="caption">לא מוכר בכוח. מבין את הלקוח, מסדר תשובה, ומראה לך למה.</div>', unsafe_allow_html=True)
st.markdown("""
<div class="card">
  <div class="clean">לקוח: “היי, אני צריכה חינה ל־150 איש. אפשר לקבל תפריט ומחיר?”</div>
  <div style="height:10px"></div>
  <div class="ai-note">תשובה מוצעת: “בשמחה. כדי לדייק לך הצעה שמתאימה באמת, אשאל קודם כמה דברים קצרים: איפה האירוע, האם יש סידור/פריסה, ומה הכי חשוב לך — שפע, נראות, מחיר או מינימום התעסקות?”</div>
  <hr>
  <div class="item"><div class="avatar">✓</div><div><div class="item-title">נאסף</div><div class="item-sub">חינה, 150 איש, פתח תקווה, ערב</div></div><div></div></div>
  <div class="item"><div class="avatar">?</div><div><div class="item-title">חסר</div><div class="item-sub">מיקום מדויק, סוג הגשה, רמת תפריט</div></div><div></div></div>
  <div class="item"><div class="avatar">!</div><div><div class="item-title">גבול AI</div><div class="item-sub">לא שולח מחיר בלי אישור שלך</div></div><div></div></div>
</div>
""", unsafe_allow_html=True)

# Events
st.markdown('<div class="section-title">איך החודש נראה</div><div class="caption">תמונה מהירה של עומס, כסף ודברים פתוחים.</div>', unsafe_allow_html=True)
event_html = ""
for d,t,m,s,c in events:
    event_html += f"""
    <div class="shopline">
      <div class="status {c}"></div>
      <div><div class="item-title">{t}</div><div class="item-sub">{d} · {m}</div></div>
      <div class="tag">{s}</div>
    </div>
    """
st.markdown(f"""
<div class="card">
  <div class="grid2">
    <div class="metric"><div class="label">הכנסות צפויות</div><div class="num gold">₪26.2K</div><div class="hint">לפני הוצאות</div></div>
    <div class="metric"><div class="label">ימים עמוסים</div><div class="num">3</div><div class="hint">דורשים הכנה</div></div>
  </div>
  <div class="shop">{event_html}</div>
</div>
""", unsafe_allow_html=True)

# Shopping
st.markdown('<div class="section-title">קניות בלי טבלה</div><div class="caption">כל מוצר הוא שורת פעולה: מה חסר, כמה, ומה לעשות.</div>', unsafe_allow_html=True)
shop_html = ""
for name, qty, status, color, note in shopping:
    shop_html += f"""
    <div class="shopline">
      <div class="status {color}"></div>
      <div><div class="item-title">{name}</div><div class="item-sub">{qty} · {note}</div></div>
      <div class="tag">{status}</div>
    </div>
    """
st.markdown(f"""
<div class="card">
  <div class="row">
    <div class="stack"><div class="tag gold">אירוע נבחר</div><div class="name">חינה משפחת ביטון</div><div class="meta">קניות משוערות לפי 150 אורחים</div></div>
    <div class="big-money">₪2.45K</div>
  </div>
  <div class="shop">{shop_html}</div>
  <div style="height:12px"></div>
  <div class="warn-note">AI: מחיר העגבניות עלה. כדאי לבדוק ספק נוסף לפני סגירה.</div>
</div>
""", unsafe_allow_html=True)

# Menus
st.markdown('<div class="section-title">תפריטים</div><div class="caption">בינתיים נקי ופשוט — נעמיק בזה אחרי שהזרימה המרכזית מושלמת.</div>', unsafe_allow_html=True)
st.markdown("""
<div class="card">
  <div class="item"><div class="avatar">₪</div><div><div class="item-title">חינה פרימיום</div><div class="item-sub">100–250 אורחים · מחיר לאורח: ₪56</div></div><div class="tag green">פעיל</div></div>
  <div class="item"><div class="avatar">✓</div><div><div class="item-title">מה AI עושה</div><div class="item-sub">ממליץ על תפריט לפי סוג אירוע וכמות</div></div><div></div></div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="bottom">
  <div class="navitem active"><span class="ico">◦</span>היום</div>
  <div class="navitem"><span class="ico">◌</span>לידים</div>
  <div class="navitem"><span class="ico">□</span>אירועים</div>
  <div class="navitem"><span class="ico">▤</span>קניות</div>
  <div class="navitem"><span class="ico">✦</span>AI</div>
</div>
""", unsafe_allow_html=True)
