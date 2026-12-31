REPO='/home/claude/weshbyte-media/'
import sys; sys.path.insert(0,REPO+'studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbstory import story
P=REPO+'media/2026-12-31/'; D=REPO+'media/gen/2026-12-31/'; Y8=REPO+'media/gen/2026-12-28/'
import os; os.makedirs(P,exist_ok=True)
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what=sys.argv[1:]
if 'tech2027' in what:
    render([scene_image(D+'t7_phone.jpg',[iw('واش يجينا',96),ik('في 2027؟',100)],'حسب تقارير جمعتها الجزيرة',dur=2.0),
            scene_image(D+'t7_phone.jpg',[iw('آيفون',100),ik('20 سنة',110)],'آبل تحضّر قريب 15 جهاز جديد، حسب بلومبرغ',dur=2.0),
            scene_image(D+'t7_pendant.jpg',[iw('OpenAI',96),ik('جهاز بلا شاشة',86)],'أول جهاز تاعها، حسب فورتشن',dur=2.0),
            scene_image(D+'t7_robot2.jpg',[iw('سامسونغ',96),ik('روبوت للدار',96)],'ممكن تكشفو في معرض لاس فيغاس في جانفي',dur=2.0),
            scene_image(D+'t7_flex.jpg',[iw('آيفون ولا الروبوت؟',80),ik('واش تستنى؟',100)],'قولولنا في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2026-12-31_reel_tech_2027.mp4')
if 'night' in what:
    render([scene_image(D+'ny_balcony.jpg',[iw('صوّر سهرة',90),ik('رأس العام',100)],'بلا ما تطلع ضبابية',dur=2.0),
            scene_image(D+'ny_sky.jpg',[iw('آيفون 11 وما فوق',80),ik('وضع الليل',100)],'يشعل وحدو في الظلام',dur=2.0),
            scene_image(Y8+'st_clean.jpg',[iw('بيكسل',96),ik('Night Sight',90)],'اختارو في الكاميرا',dur=2.0),
            scene_image(D+'ny_balcony.jpg',[iw('حبس التليفون',86),ik('ما تتحركش',100)],'حتى يكمل التصوير، ولا حطّو على حاجة ثابتة',dur=2.0),
            scene_image(D+'ny_sky.jpg',[iw('فيديو ولا تصويرة؟',80),ik('واش تفضّل؟',96)],'قولولنا في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2026-12-31_reel_night_photos.mp4')
if 'story' in what:
    story(D+'ny_ask.jpg', P+'2026-12-31_story_poll.jpg',
          [('سؤال سريع',80,WHITE,False),('واش تستنى في 2027؟',64,INK,True),('آيفون ولا روبوت؟',64,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
print('done',what)
