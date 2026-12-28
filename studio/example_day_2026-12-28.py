REPO='/home/claude/weshbyte-media/'
import sys; sys.path.insert(0,REPO+'studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P=REPO+'media/2026-12-28/'; D=REPO+'media/gen/2026-12-28/'
Y6=REPO+'media/gen/2026-12-26/'; Y7=REPO+'media/gen/2026-12-27/'; Y3=REPO+'media/gen/2026-12-23/'
import os; os.makedirs(P,exist_ok=True)
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what=sys.argv[1:]
if 'storage' in what:
    render([scene_image(D+'st_full.jpg',[iw('الذاكرة عامرة؟',90),ik('فرّغها في دقيقة',84)],'قبل ما تدخل 2027',dur=2.0),
            scene_image(D+'st_blocks.jpg',[iw('آيفون',90),ik('Stockage iPhone',80)],'نحّي التطبيق وخلّي معلوماتو',dur=2.0),
            scene_image(D+'st_dust.jpg',[iw('أندرويد',90),ik('Files by Google',80)],'ونظّف الملفات اللي ما تلزمكش',dur=2.0),
            scene_image(D+'st_clean.jpg',[iw('الصور ولا الفيديوهات؟',80),ik('شكون عامرو؟',96)],'قولولنا في الكومنتير',dur=2.0),
            scene_image(D+'st_full.jpg',[iw('قبل 2027',96),ik('خفّف تليفونك',90)],'وسجّل الفيديو',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2026-12-28_reel_storage.mp4')
if 'news' in what:
    news_card(D+'sr_search2.jpg', P+'2026-12-28_news_searches_2026.jpg', 'واش قلّبو الجزائريين في 2026؟ الذكاء الاصطناعي وكأس العالم', tag='ترند', source='الشروق', ai=True)
if 'carousel' in what:
    T=5
    carousel_cover(D+'nw_cover.jpg', P+'2026-12-28_carousel_1.jpg', 'قبل 2027', tag='نصائح', sub='4 حوايج دير في تليفونك', ai=True)
    carousel_point(Y6+'pb_cloud.jpg', P+'2026-12-28_carousel_2.jpg', 1, 'نسخة احتياطية للصور', 'جوجل يعطيك 15 جيغا بالمجان مقسومين مع الإيميل والدرايف، وآيكلاود يعطيك 5 جيغا.', 2, T, ai=True)
    carousel_point(D+'st_blocks.jpg', P+'2026-12-28_carousel_3.jpg', 2, 'فرّغ الذاكرة', 'آيفون: الإعدادات ثم عام ثم التخزين. أندرويد: تطبيق ملفات جوجل ثم تنظيف.', 3, T, ai=True)
    carousel_point(D+'wa_gear.jpg', P+'2026-12-28_carousel_4.jpg', 3, 'حدّث النظام', 'واتساب يلزمو أندرويد 6 ولا أحدث، وآيفون بنسخة 15.5 ولا أحدث.', 4, T, ai=True)
    carousel_point(Y3+'al_hand.jpg', P+'2026-12-28_carousel_5.jpg', 4, 'شعّل تنبيهات الطوارئ', 'البث الخلوي مبرمج في الجزائر في 2027. سجّلها وتابع واش بايت.', 5, T, ai=True)
if 'story1' in what:
    story(Y7+'sm_bubble.jpg', P+'2026-12-28_story_1.jpg',
          [('سؤال سريع',80,WHITE,False),('واش تستعمل أكثر؟',64,INK,True),('ChatGPT / Gemini',64,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
if 'story2' in what:
    story(D+'wa_old.jpg', P+'2026-12-28_story_2.jpg',
          [('الليلة على 20:00',80,WHITE,False),('واتساب في 2027',72,INK,True),('تليفونك معني؟',64,WHITE,False)],
          tag='جديد', cta='ما تفوتوش الريل')
if 'newsreel' in what:
    render([scene_image(D+'sr_search2.jpg',[iw('واش قلّبو الجزائريين',80),ik('في 2026؟',100)],'حسب جريدة الشروق',dur=2.4),
            scene_image(D+'sr_desk.jpg',[iw('الذكاء الاصطناعي',84),ik('ChatGPT · Gemini · Claude',58)],'للترجمة والتلخيص والقراية',dur=2.4),
            scene_image(D+'sr_ball.jpg',[iw('كأس العالم',90),ik('عدل 3',110)],'ونتائج الباك والبيام',dur=2.4),
            scene_image(D+'sr_bay.jpg',[iw('الذكاء الاصطناعي',84),ik('للقراية ولا للخدمة؟',76)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-28_reel_searches_2026.mp4')
if 'whatsapp' in what:
    render([scene_image(D+'wa_old.jpg',[iw('واتساب يحبس',90),ik('في 2027؟',100)],'القوائم اللي راهي تدور ماشي رسمية',dur=2.0),
            scene_image(D+'wa_two.jpg',[iw('أندرويد 6',96),ik('ولا أحدث',100)],'من 8 سبتمبر 2026',dur=2.0),
            scene_image(D+'wa_gear.jpg',[iw('آيفون 15.5',96),ik('ولا أحدث',100)],'من 30 نوفمبر 2026',dur=2.0),
            scene_image(D+'wa_bubbles.jpg',[iw('شوف نسخة',90),ik('النظام تاعك',96)],'في الإعدادات، ودير التحديث',dur=2.0),
            scene_image(D+'st_clean.jpg',[iw('تليفونك',96),ik('جديد ولا قديم؟',90)],'قولولنا في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2026-12-28_reel_whatsapp_2027.mp4')
print('done',what)
