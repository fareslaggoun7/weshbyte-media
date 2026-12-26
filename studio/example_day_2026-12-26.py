REPO='/home/claude/weshbyte-media/'
import sys; sys.path.insert(0,REPO+'studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P=REPO+'media/2026-12-26/'; D=REPO+'media/gen/2026-12-26/'
import os; os.makedirs(P,exist_ok=True)
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what=sys.argv[1:]
if 'data' in what:
    render([scene_image(D+'dt_cafe.jpg',[iw('الفورفي يطير؟',90),ik('شكون ياكلو؟',100)],'تليفونك يقولك',dur=2.4),
            scene_image(D+'dt_list2.jpg',[iw('آيفون',90),ik('البيانات الخلوية',84)],'تشوف كل تطبيق وتقدر تطفيلو الداتا',dur=2.4),
            scene_image(D+'dt_meter.jpg',[iw('أندرويد',90),ik('استهلاك البيانات',80)],'ابحث عليها في الإعدادات',dur=2.4),
            scene_image(D+'dt_wifi2.jpg',[iw('شكون ياكل أكثر؟',84),ik('تيك توك ولا يوتيوب؟',76)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-26_reel_data_apps.mp4')
if 'news' in what:
    news_card(D+'dz_tap2.jpg', P+'2026-12-26_news_djezzy_bna.jpg', 'جازي والبنك الوطني الجزائري يجهزو نقاط البيع بأجهزة الدفع بالبطاقة', tag='دفع إلكتروني', source='وكالة الأنباء الجزائرية', ai=True)
if 'carousel' in what:
    T=5
    carousel_cover(D+'bm_lock.jpg', P+'2026-12-26_carousel_1.jpg', 'بريدي موب تاعك محمي؟', tag='أمان', sub='4 حوايج لازم تعرفهم', ai=True)
    carousel_point(D+'bm_hands.jpg', P+'2026-12-26_carousel_2.jpg', 1, 'حمّلو غير من المتجر', 'من المتاجر الرسمية برك، وعمرك ما تحمّلو من رابط.', 2, T, ai=True)
    carousel_point(D+'bm_warn.jpg', P+'2026-12-26_carousel_3.jpg', 2, 'الكود السري ما يتعطاش', 'لا الكود اللي يوصلك، لا معلومات البطاقة الذهبية، لحتى واحد.', 3, T, ai=True)
    carousel_point(D+'bm_atm2.jpg', P+'2026-12-26_carousel_4.jpg', 3, 'إذا تنصبت عليك', 'روح لشباك آلي تاع البريد ووقّف بريدي موب من خدمات الهاتف، خبّي الميساجات وبلّغ الأمن.', 4, T, ai=True)
    carousel_cta(D+'bm_lock.jpg', P+'2026-12-26_carousel_5.jpg', 'للشكوى عيّط على 1530', 'سجّلها وابعثها لعايلتك، وتابع واش بايت', ai=True)
if 'story1' in what:
    story(D+'pl_phones.jpg', P+'2026-12-26_story_1.jpg',
          [('سؤال سريع',80,WHITE,False),('شكون ياكل الداتا تاعك؟',64,INK,True),('تيك توك ولا يوتيوب؟',64,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
if 'story2' in what:
    story(D+'dz_term.jpg', P+'2026-12-26_story_2.jpg',
          [('الليلة على 19:00',80,WHITE,False),('الدفع بالبطاقة',72,INK,True),('في نقاط بيع جازي',64,WHITE,False)],
          tag='جديد', cta='ما تفوتوش الريل')
if 'newsreel' in what:
    render([scene_image(D+'dz_tap2.jpg',[iw('البطاقة',96),ik('ولا الكاش؟',100)],'نقاط بيع جازي راح تقبل البطاقة',dur=2.4),
            scene_image(D+'dz_shop2.jpg',[iw('اتفاقية',90),ik('جازي والبنك الوطني',78)],'لتجهيز نقاط البيع بأجهزة الدفع',dur=2.4),
            scene_image(D+'dz_phone.jpg',[iw('الطلب',90),ik('عن بُعد',100)],'ومتابعة التركيب من التليفون',dur=2.4),
            scene_image(D+'dz_box2.jpg',[iw('تخلّص بالبطاقة',84),ik('ولا بالكاش؟',100)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-26_reel_djezzy_bna.mp4')
if 'backup' in what:
    render([scene_image(D+'pb_fire2.jpg',[iw('تصاور العام كامل',84),ik('غير في التليفون؟',88)],'قبل ما تدخل 2027',dur=2.0),
            scene_image(D+'pb_cracked.jpg',[iw('إذا ضاع ولا تكسّر',80),ik('يروحو',110)],'كامل',dur=2.0),
            scene_image(D+'pb_cloud.jpg',[iw('جوجل يعطيك',88),ik('15 جيغا',100)],'بالمجان، مقسومين مع الإيميل والدرايف',dur=2.0),
            scene_image(D+'pb_cloud.jpg',[iw('آيكلاود يعطيك',84),ik('5 جيغا',110)],'بالمجان، شعّل النسخ الاحتياطي اليوم',dur=2.0),
            scene_image(D+'pb_fire2.jpg',[iw('عندك نسخة',86),ik('ولا عمرك؟',100)],'قولولنا في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2026-12-26_reel_photo_backup.mp4')
if 'speed' in what:
    render([scene_image(D+'sp_highway.jpg',[iw('شكون أسرع',90),ik('في نوفمبر؟',100)],'متوسط سرعة التحميل',dur=2.0),
            scene_image(D+'sp_gauge.jpg',[iw('موبيليس',90),ik('74.4 ميغا',100)],'الأولى',dur=2.0),
            scene_image(D+'sp_tower.jpg',[iw('أوريدو',90),ik('71.1 ميغا',100)],'الثانية',dur=2.0),
            scene_image(D+'sp_city.jpg',[iw('جازي',90),ik('16.1 ميغا',100)],'الثالثة',dur=2.0),
            scene_image(D+'dt_cafe.jpg',[iw('جرّب السرعة',86),ik('وقولنا الرقم',96)],'والولاية في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2026-12-26_reel_5gmark_speed.mp4')
print('done',what)
