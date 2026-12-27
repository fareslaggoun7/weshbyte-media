REPO='/home/claude/weshbyte-media/'
import sys; sys.path.insert(0,REPO+'studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P=REPO+'media/2026-12-27/'; D=REPO+'media/gen/2026-12-27/'; Y=REPO+'media/gen/2026-12-26/'
import os; os.makedirs(P,exist_ok=True)
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what=sys.argv[1:]
if 'edahabia' in what:
    render([scene_image(Y+'dz_tap2.jpg',[iw('البطاقة الذهبية',84),ik('ما مشاتش؟',100)],'قبل ما تعاود، شوف هاذو',dur=2.0),
            scene_image(Y+'ed_card.jpg',[iw('الكود السري',86),ik('كتبتو صحيح؟',96)],'والرصيد شوفو في ECCP',dur=2.0),
            scene_image(Y+'dz_shop2.jpg',[iw('المبلغ',90),ik('شوفو في الشاشة',90)],'قبل ما تأكد',dur=2.0),
            scene_image(Y+'ed_laptop.jpg',[iw('ما تفوتش',86),ik('3 محاولات',100)],'باش ما تتضررش البطاقة',dur=2.0),
            scene_image(Y+'ed_card.jpg',[iw('بالبطاقة',90),ik('ولا بالكاش؟',100)],'قولولنا في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2026-12-27_reel_edahabia_refused.mp4')
if 'news' in what:
    news_card(D+'sm_face.jpg', P+'2026-12-27_news_fake_sms.jpg', 'وصلك ميساج «وصلتك دراهم»؟ ما تحلّوش، احتيال', tag='احتيال', source='بريد الجزائر', ai=True)
if 'tiktok' in what:
    render([scene_image(D+'tt_album.jpg',[iw('عامك كامل',90),ik('في فيديو واحد',90)],'جديد تيك توك لنهاية العام',dur=2.0),
            scene_image(D+'tt_couch.jpg',[iw('تلقاه',90),ik('في الكاميرا',96)],'ولا في الصفحة الرئيسية ولا البحث',dur=2.0),
            scene_image(D+'tt_polaroid.jpg',[iw('يجمع',90),ik('بوستاتك العامة',88)],'ولا صور وفيديوهات من التليفون',dur=2.0),
            scene_image(D+'tt_city.jpg',[iw('يبان',90),ik('حتى 6 جانفي',96)],'ويبقى خاص حتى تنشرو',dur=2.0),
            scene_image(D+'sm_night.jpg',[iw('تنشرو',90),ik('ولا يبقى عندك؟',88)],'قولولنا في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2026-12-27_reel_tiktok_recap.mp4')
if 'story1' in what:
    story(D+'sm_bubble.jpg', P+'2026-12-27_story_1.jpg',
          [('سؤال سريع',80,WHITE,False),('وصلك ميساج «وصلتك دراهم»؟',56,INK,True),('إيه ولا لا؟',64,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
if 'story2' in what:
    story(D+'yt_wall.jpg', P+'2026-12-27_story_2.jpg',
          [('الليلة على 20:00',80,WHITE,False),('أكثر قنوات يوتيوب مشاهدة',56,INK,True),('في 2026، تعرفهم؟',64,WHITE,False)],
          tag='جديد', cta='ما تفوتوش الريل')
if 'newsreel' in what:
    render([scene_image(D+'sm_night.jpg',[iw('«وصلتك دراهم»',84),ik('في ميساج؟',100)],'ما تحلّوش',dur=2.4),
            scene_image(D+'sm_hood.jpg',[iw('بريد الجزائر',86),ik('ما يبعثش هاذو',90)],'بريدي موب ما يبعثش ميساج للتحويل',dur=2.4),
            scene_image(D+'sm_red.jpg',[iw('امسحو',90),ik('والكود ما تعطيه',88)],'لحتى واحد، حتى لو قال راني من البريد',dur=2.4),
            scene_image(Y+'bm_hands.jpg',[iw('بارطاجيها',90),ik('لعايلتك',100)],'تعرف واحد وصلو كيما هذا؟',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-27_reel_fake_sms.mp4')
print('done',what)
