"""src/*.html (plain lessons) -> docs/ (Grow With Khalaf branding). Run: python3 build.py"""
import re, html, pathlib
R=pathlib.Path(__file__).parent; D=R/'docs'
URL='https://mohamedkhalafalla.github.io/hubspot-rev-course/'
IG='https://instagram.com/growithkhalaf'; ACAD='https://academy.hubspot.com/courses/revenue-operations'
L=[ # file, out, title, one line, tools
 ('lesson1-intro','lesson-1','يعني إيه RevOps؟','ليه النمو بالتوظيف بس بيوقف، وإزاي الإيراد يكبر أسرع من التكلفة.','حاسبة Scale، وتقييم شركتك من 40'),
 ('lesson2-flywheel','lesson-2','الـ Flywheel','القوة اللي بتسرّع البيزنس، والاحتكاك اللي بيبطّأه.','عجلة بتتحرك، وترتيب أولويات'),
 ('lesson3-sla','lesson-3','الـ SLA بين التسويق والمبيعات','اتفاقية بأرقام تخلي الفريقين شايلين نفس الهدف.','حاسبة SLA كاملة'),
 ('lesson4-sales-process','lesson-4','رسم الـ Sales Process','خطوات بيع واضحة يقدر الفريق كله يمشي عليها.','ألعاب تصنيف وتمارين'),
 ('lesson5-systems','lesson-5','الأنظمة والبيانات','العملية الأول، بعدها البيانات، وفي الآخر الأدوات.','مراجعة الـ Tech stack'),
 ('lesson6-communicating-value','lesson-6','إقناع الإدارة','تترجم شغل الـ RevOps للغة الفلوس اللي الإدارة بتفهمها.','حاسبة Business case'),
 ('lesson7-team-structure','lesson-7','هيكلة الفريق','تكسر الـ Silos وترتب الفرق حوالين رحلة العميل.','رسم هيكل، وحاسبة تكلفة التنسيق'),
 ('lesson8-hiring','lesson-8','توظيف الفريق','تعرف محتاج مين، وتختبره إزاي قبل ما توظفه.','مربع المرشحين، وبطاقة تقييم'),
]
HEX={'#1d2bd8':'#00273C','#d9480f':'#FF660F','#2f9e5a':'#16ECED','#d0453a':'#FF660F','#14110f':'#00273C','#5b5866':'#48606E','#ffb38f':'#16ECED','#ff8a50':'#FF660F','#ffcfb8':'#16ECED','#d6d9ff':'#D2FFFF','#e8e9ff':'#D2FFFF',
 '#f1f2f6':'#EFFCFD','#dcdde6':'#D3E1E6','#eef0ff':'#D2FFFF','#fff3ec':'#FDEEE5','#fff8f3':'#FAD9C6','#e3f6ea':'#D2FFFF','#fde8e6':'#FAD9C6','#6f78e8':'#0A3A55','#c9cdf7':'#D2FFFF','#e9ebf5':'#D2FFFF','#b9c0ff':'#D2FFFF','#7e88ff':'#16ECED','#0e1470':'#00273C','#ff6b4a':'#FF660F'}
def brand(t):
    t=re.sub(r'light-dark\(\s*(#[0-9a-fA-F]+|[\w-]+)\s*,\s*[^)]+\)',r'\1',t)
    t=re.sub(r'#[0-9a-fA-F]{6}\b',lambda m:HEX.get(m[0].lower(),m[0]),t)
    t=re.sub(r'<link[^>]*fonts\.g[^>]*>\s*','',t); t=re.sub(r'<meta name="claude:[^>]*>\s*','',t)
    t=re.sub('[\U0001F000-\U0001FAFF\u2600-\u26FF\u2B50\u2705\u274C]\uFE0F?\u200D?[\u2640\u2642]?\uFE0F? ?','',t)
    t=re.sub(r'(?<![\u0600-\u06FF])و(<b>|<span class="en">)?(?=[A-Za-z])',r'و \1',t)
    return t.replace('"IBM Plex Sans Arabic"','Cairo').replace("'IBM Plex Sans Arabic'",'Cairo').replace('"Inter"','Cairo').replace('Inter','Cairo').replace('color-scheme:light dark','color-scheme:light')
def head(title,desc,path):
    e=html.escape
    return f'''<meta name="description" content="{e(desc)}">
<meta property="og:type" content="article"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{URL}{path}"><meta property="og:image" content="{URL}assets/og.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#00273C"><link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="stylesheet" href="assets/brand.css">
'''
def top(btn='<a class="pillb" href="./">كل الدروس</a>'):
    return f'<div class="topbar"><div class="tin"><a class="brand" href="./"><img src="assets/avatar.jpg" alt="" width="38" height="38"><span>growithkhalaf</span></a>{btn}</div></div>\n'
FOOT=f'''<footer class="band stage"><div class="in"><a class="brand" href="./"><img src="assets/avatar.jpg" alt="" width="38" height="38"><span>growithkhalaf</span></a>
<p>شرح عربي مستقل من <a href="{IG}">Grow With Khalaf</a> لكورس <bdi dir="ltr">Revenue Operations Certification</bdi>. مش تابع لـ HubSpot ولا معتمد منها، والأسئلة من تأليفنا مش من الامتحان الرسمي. HubSpot علامة تجارية لصاحبتها.</p>
<p>الكورس الأصلي والشهادة: <a href="{ACAD}">HubSpot Academy</a></p></div></footer>
'''
def pager(i):
    def a(j,cls,lab):
        if j<0: return '<a href="./"><small>البداية</small><b>كل الدروس</b></a>'
        if j>=len(L): return '<a class="n" href="summary.html#l9"><small>التالي: الدرس 9</small><b>ملخص التقييم والتحسين</b></a>'
        return f'<a class="{cls}" href="{L[j][1]}.html"><small>{lab}: الدرس {j+1}</small><b>{L[j][2]}</b></a>'
    return f'<section class="band" aria-label="التنقل بين الدروس"><div class="pager">{a(i-1,"p","السابق")}{a(i+1,"n","التالي")}</div></section>\n'
def page(src,out,title,desc,pg):
    t=brand((R/'src'/f'{src}.html').read_text('utf8'))
    t=re.sub(r'<title>.*?</title>',f'<title>{html.escape(title)} | Grow With Khalaf</title>',t,count=1)
    t=t.replace('</head>',head(title,desc,out+'.html')+'</head>',1).replace('<body>','<body>\n'+top(),1)
    t=re.sub(r'REVOPS CERTIFICATION · LESSON (\d)',r'HubSpot Rev Course · الدرس \1',t)
    t=t.replace('OUTSIDE THE COURSE','بحث خارجي')
    t=re.sub(r'<footer.*?</footer>','',t,flags=re.S)
    i=t.index('</main>')+7 if '</main>' in t else t.rindex('<script')
    t=t[:i]+'\n'+pg+FOOT+t[i:]
    (D/f'{out}.html').write_text(t,'utf8')
for i,(s,o,t,d,_) in enumerate(L): page(s,o,f'الدرس {i+1}: {t}',d,pager(i))
page('revops-guide','summary','ملخص كورس RevOps كامل','الدروس التسعة في صفحة واحدة، مع حاسبات وقاموس مصطلحات.','')
p=D/'summary.html'; t=p.read_text('utf8')
t=t.replace('، من الملفات اللي على الديسكتوب (التسعة دروس والـ Workbook)','، التسعة دروس والـ Workbook').replace('التعريف اللي هتقابله في الامتحان:','التعريف:')
p.write_text(t,'utf8')
cards=''.join(f'<a class="cell{" big" if i==0 else ""}" href="{o}.html"><span class="no">{i+1}</span><h3>{t}</h3><p>{d}</p><span class="tl">{x}</span></a>' for i,(s,o,t,d,x) in enumerate(L))
cards+='<a class="cell soon" href="summary.html#l9"><span class="no">9</span><h3>التقييم والتحسين</h3><p>إزاي تراجع استراتيجيتك وتحسنها كل ربع سنة.</p><span class="tl">ملخص دلوقتي، والشرح الكامل قريب</span></a>'
desc='شرح كورس Revenue Operations من HubSpot Academy بالمصري، درس بدرس، بحاسبات وتمارين وأسئلة.'
(D/'index.html').write_text(f'''<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>HubSpot Rev Course بالعربي | Grow With Khalaf</title>
{head('HubSpot Rev Course بالعربي',desc,'')}<style>
*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:#fff;color:var(--ink);overflow-x:clip}}p{{margin:0}}
.band{{padding:clamp(56px,7vw,100px) max(5vw,16px)}}.in{{max-width:1240px;margin:auto}}
.hero .kicker{{font-size:15px}}.hero h1{{font-size:clamp(38px,6vw,68px);margin:0 0 16px;max-width:17ch;line-height:1.3}}.hero h1 b{{color:var(--orange);font-weight:800}}
.hero p.lead{{font-size:clamp(18px,2vw,22px);max-width:640px;margin-bottom:28px}}.ct{{display:flex;flex-wrap:wrap;gap:12px}}.ct .pillb{{min-height:52px;padding:0 28px;font-size:17px}}
.nums{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:56px;padding-top:28px;border-top:1px solid rgba(255,255,255,.16)}}.nums b{{display:block;font-size:clamp(34px,5vw,56px);line-height:1.2;color:var(--orange);font-weight:800}}.nums span{{color:rgba(255,255,255,.8)}}
h2{{font-size:clamp(28px,4vw,44px);margin:0 0 8px}}.sub{{color:var(--soft);font-size:19px;margin-bottom:36px;max-width:60ch}}
.bento{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}}
.cell{{display:flex;flex-direction:column;background:var(--grey);border:1px solid var(--line);border-radius:20px;padding:26px;text-decoration:none;color:var(--ink);transition:transform .2s,box-shadow .2s}}
.cell:hover{{transform:translateY(-4px);box-shadow:0 24px 50px -28px rgba(0,39,60,.45)}}
.no{{width:44px;height:44px;border-radius:14px;background:var(--navy);color:var(--cyan);display:grid;place-items:center;font-weight:800;font-size:20px;margin-bottom:26px}}
.cell h3{{margin:0 0 4px;font-size:22px;line-height:1.5}}.cell p{{color:var(--soft);font-size:16px}}.tl{{margin-top:auto;padding-top:16px;font-size:15px;font-weight:700;color:var(--hot)}}
.cell.big{{grid-column:span 2;grid-row:span 1;background:var(--navy);color:#fff;border:0}}.cell.big p{{color:rgba(255,255,255,.78);font-size:18px}}.cell.big h3{{font-size:30px}}.cell.big .no{{background:var(--cyan);color:var(--navy)}}.cell.big .tl{{color:var(--cyan)}}
.cell.soon{{background:#fff;border:2px dashed var(--line)}}.cell.sumc{{grid-column:span 2;background:var(--peach);border:0}}.cell.sumc p,.cell.sumc .tl{{color:var(--navy)}}
.how{{background:var(--ice)}}.how ol{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:28px;counter-reset:h}}.how li{{counter-increment:h;border-top:2px solid var(--navy);padding-top:16px}}.how li::before{{content:counter(h);font-size:44px;line-height:1.2;font-weight:800;color:var(--orange);display:block}}.how li b{{display:block;font-size:20px}}
.brand span{{font-size:18px}}
@media(max-width:900px){{.bento{{grid-template-columns:repeat(2,1fr)}}.how ol{{grid-template-columns:1fr}}}}
@media(max-width:600px){{.bento{{grid-template-columns:1fr}}.cell.big,.cell.sumc{{grid-column:auto}}.ct .pillb{{width:100%}}.nums{{gap:12px}}.nums span{{font-size:14px}}}}
@media(prefers-reduced-motion:reduce){{.cell{{transition:none}}}}
</style></head><body>
{top(f'<a class="pillb" href="{IG}">تابعني</a>')}
<header class="band hero"><div class="in"><div class="kicker" dir="ltr">HubSpot Rev Course</div>
<h1>كورس الـ RevOps من HubSpot، <b>بالمصري</b></h1>
<p class="lead">كل درس مشروح بعمق، ومعاه حاسبات تجربها بأرقام شركتك، وأسئلة تختبر بيها نفسك، وأمثلة من برّه الكورس.</p>
<div class="ct"><a class="pillb" href="lesson-1.html">ابدأ بالدرس الأول</a><a class="pillb ghost" href="summary.html">الملخص في صفحة واحدة</a></div>
<div class="nums"><div><b>8</b><span>دروس كاملة</span></div><div><b>80</b><span>سؤال تدريب</span></div><div><b>0</b><span>تسجيل أو دفع</span></div></div>
</div></header>
<main><section class="band" id="lessons"><div class="in"><h2>الدروس بالترتيب</h2><p class="sub">كل درس مبني على اللي قبله، بس تقدر تدخل على اللي محتاجه دلوقتي.</p>
<div class="bento">{cards}<a class="cell sumc" href="summary.html"><span class="no">+</span><h3>الملخص الكامل</h3><p>التسعة دروس في صفحة واحدة، للمراجعة قبل الامتحان.</p><span class="tl">حاسبات، وقاموس مصطلحات</span></a></div></div></section>
<section class="band how"><div class="in"><h2>تذاكر بيه إزاي؟</h2><p class="sub">الهدف تطبق على شركتك، مش تحفظ مصطلحات.</p><ol><li><b>اقرا وجرّب</b>كل حاسبة فيها أرقام مثال. غيّرها بأرقامك.</li><li><b>طبّق التمرين</b>في كل درس جزء من تمرين الـ Workbook على شركتك.</li><li><b>اختبر نفسك</b>10 أسئلة في آخر كل درس، ومع كل إجابة سببها.</li></ol></div></section></main>
{FOOT}</body></html>''','utf8')
left=[f'{f.name}: {m}' for f in D.glob('*.html') for m in set(re.findall(r'light-dark|Plex|ديسكتوب|/Users/|#1d2bd8',f.read_text('utf8')))]
print('built',len(list(D.glob('*.html'))),'pages; leftovers:',left)
