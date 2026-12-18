import sys; sys.path.insert(0,'REPO/studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P='/mnt/project-files/weshbyte/posts/2026-12-18/'; D='/home/claude/weshbyte-media/media/gen/2026-12-18/'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what = sys.argv[1:] or ['news','carousel','drone','adobe','efoot','stories']
if 'news' in what:
    news_card(D+'djz_desk.jpg', P+'2026-12-18_news_djezzy.jpg', 'جيزي و NESDA: حلول رقمية للمؤسسات المصغّرة', tag='مقاولاتية', source='Algérie Eco', ai=True)
if 'carousel' in what:
    carousel_cover(D+'drone_dusk.jpg', P+'2026-12-18_carousel_1.jpg', 'واش صرا في التقنية الجزائرية هاد السمانة؟', tag='ملخّص', sub='3 أخبار ما لازمش تفوتك', ai=True)
    carousel_point(D+'drone_lab.jpg', P+'2026-12-18_carousel_2.jpg', 1, 'أول اعتماد وطني لصناعة الدرونز', 'تحصّل عليه فرع CRTI SKY-TEC Engineering التابع لمركز البحث في التكنولوجيات الصناعية بالشراقة، حسب وزارة التعليم العالي (13 ديسمبر).', 2, 5, ai=True)
    carousel_point(D+'djz_meeting.jpg', P+'2026-12-18_carousel_3.jpg', 2, 'جيزي و NESDA مضاو اتفاقية إطار', 'ربط بالأنترنت وخدمات كلاود للمؤسسات المصغّرة، ومنصة مناولة تربطهم باحتياجات جيزي (14 ديسمبر).', 3, 5, ai=True)
    carousel_point(D+'speed_phone.jpg', P+'2026-12-18_carousel_4.jpg', 3, 'موبيليس الأولى في 5GMARK لشهر نوفمبر', 'معدل تحميل 74.4 ميغابت في الثانية ورفع 25.3، حسب وكالة الأنباء الجزائرية (10 ديسمبر).', 4, 5, ai=True)
    carousel_cta(D+'drone_dusk.jpg', P+'2026-12-18_carousel_5.jpg', 'سجّلها وتابعنا', 'كل سمانة ملخّص جديد على واش بايت', ai=True)
if 'drone' in what:
    render([scene_image(D+'drone_lab.jpg',[iw('لأول',80),iw('مرة',80),iw('في',70,400),ik('الجزائر',110)],'اعتماد وطني لصناعة الدرونز',dur=3.2),
            scene_image(D+'drone_parts.jpg',[ik('CRTI SKY-TEC',100),iw('Engineering',80)],'فرع تابع لمركز CRTI بالشراقة',dur=3.6),
            scene_image(D+'drone_lab.jpg',[iw('من',70,400),iw('المخبر',90),iw('إلى',70,400),ik('المصنع',110)],'حسب بيان وزارة التعليم العالي',dur=3.4),
            scene_image(D+'drone_farm.jpg',[iw('الفلاحة؟',90),iw('الخرائط؟',90),ik('الإسعاف؟',110)],'وين تحبو يخدمو أولا؟ قولولنا',dur=3.4),
            scene_outro(OUT)], P+'2026-12-18_reel_drones.mp4')
if 'adobe' in what:
    render([scene_image(D+'ado_desk.jpg',[iw('فوتوشوب',90),iw('بلا',70,400),ik('ذكاء اصطناعي؟',100)],'دوكا تقدر تطفيه',dur=3.2),
            scene_image(D+'ado_toggle.jpg',[iw('Preferences',90),ik('Enable generative AI',80)],'نحّي العلامة وعاود شعّل البرنامج',dur=3.6),
            scene_image(D+'ado_desk.jpg',[iw('Generative Fill',80),ik('يولّي رمادي',100)],'و Select Subject يبقى يخدم',dur=3.4),
            scene_image(D+'ado_camera2.jpg',[iw('فوتوشوب',80),ik('28.1',110),iw('لايتروم',80),ik('10.1',110)],'و Illustrator و InDesign في جانفي',dur=3.8),
            scene_outro(OUT)], P+'2026-12-18_reel_adobe.mp4')
if 'efoot' in what:
    render([scene_image(D+'ef_phone.jpg',[ik('eFootball v5.4.0',96),iw('واش جاب؟',90)],'حسب ملاحظات كونامي',dur=3.2),
            scene_image(D+'ef_sofa.jpg',[iw('حدث جديد',90),ik('Master League Sprint',80)],'وقت محدود، تسيّر فريقك بسرعة',dur=3.4),
            scene_image(D+'ef_phone.jpg',[iw('على',70,400),iw('الموبايل',90),ik('Easy',110),iw('للفينتات',90)],'نوع أوامر جديد مع Smart و Advanced',dur=3.4),
            scene_image(D+'ef_ball.jpg',[iw('التيرات',90),iw('من',70,400),ik('بعيد',110),iw('أقوى شوية',90)],'والحارس يخرج في الواحد ضد واحد',dur=3.4),
            scene_stripe_title([w('تضييع',90),w('الوقت',90),w('ولّى صعيب',110,800,I,G)],'باصيات عالية في نفس البلاصة ما عادش تنفع',dur=3.2),
            scene_outro(OUT)], P+'2026-12-18_reel_efootball.mp4')
if 'stories' in what:
    story(D+'drone_farm.jpg', P+'2026-12-18_story_1.jpg',
          [('أول درون',90,WHITE,False),('صنع جزائري؟',104,INK,True),('اعتماد وطني لأول مرة',60,WHITE,False)],
          tag='جديد', cta='شوف الريل في الصفحة')
    story(D+'ado_desk.jpg', P+'2026-12-18_story_2.jpg',
          [('فوتوشوب بالذكاء الاصطناعي',72,WHITE,False),('تطفيه ولا تخليه؟',96,INK,True),('ردّ بكلمة: نطفيه ولا نخليه',58,WHITE,False)],
          tag='سؤال', cta='الريل الجديد في الصفحة')
print('done', what)
