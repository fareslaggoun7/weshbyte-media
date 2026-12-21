import sys; sys.path.insert(0,'REPO/studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P='/mnt/project-files/weshbyte/posts/2026-12-21/'; D='REPO/media/gen/2026-12-21/'; D0='REPO/media/gen/2026-12-20/'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what = sys.argv[1:] or ['news','newsreel','carousel','av','muse','annaba','stories']
if 'news' in what:
    news_card(D+'sj_laptop.jpg', P+'2026-12-21_news_sidjilcom.jpg', 'التصريح بالمستفيد الحقيقي ولّى أونلاين على SIDJILCOM', tag='رقمنة', source='TSA', ai=True)
if 'newsreel' in what:
    render([scene_image(D+'sj_hourglass.jpg',[ik('31 ديسمبر',110),iw('آخر أجل',96)],'التصريح بالمستفيد الحقيقي',dur=2.4),
            scene_image(D+'sj_laptop.jpg',[iw('ولّى',80),ik('أونلاين',110)],'على منصة SIDJILCOM تاع CNRC',dur=2.4),
            scene_image(D+'sj_window.jpg',[iw('الشركات',90),iw('و',70,400),ik('الجمعيات',100)],'تأكيد المعلومات كل عام',dur=2.4),
            scene_image(D+'sj_door.jpg',[iw('أي تغيير؟',90),ik('30 يوم',110)],'باش تصرّح بيه',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-21_reel_sidjilcom.mp4')
if 'carousel' in what:
    carousel_cover(D+'cd_blocks.jpg', P+'2026-12-21_carousel_1.jpg', 'بلاصة السكرول: ولادك يتعلمو البرمجة', tag='عطلة الشتاء', sub='3 مواقع مجانية', ai=True)
    carousel_point(D+'cd_blocks.jpg', P+'2026-12-21_carousel_2.jpg', 1, 'Scratch', 'برمجة بالبلوكات: يصنعو لعبة ولا قصة متحركة.', 2, 5, ai=True)
    carousel_point(D+'cd_robot.jpg', P+'2026-12-21_carousel_3.jpg', 2, 'Code.org', 'دروس قصيرة على شكل ألعاب.', 3, 5, ai=True)
    carousel_point(D+'cd_tablet.jpg', P+'2026-12-21_carousel_4.jpg', 3, 'Khan Academy', 'دروس البرمجة خطوة بخطوة.', 4, 5, ai=True)
    carousel_cta(D+'cd_robot.jpg', P+'2026-12-21_carousel_5.jpg', 'احفظ البوست', 'وبعثو لعايلتك', ai=True)
if 'av' in what:
    render([scene_image(D+'av_cowork.jpg',[ik('+200',120),iw('ستارت أب',96)],'في برامج Algeria Venture من 2021',dur=2.4),
            scene_image(D0+'av_signing2.jpg',[ik('Algeria Venture',90),iw('و ASEC',90)],'مضاو اتفاقية يوم 20 ديسمبر',dur=2.6),
            scene_image(D+'av_hall.jpg',[iw('الهدف؟',90),ik('الشركات الكبرى',96)],'ربط الستارت أب بحاجياتها',dur=2.6),
            scene_image(D+'av_cowork.jpg',[iw('مرافقة',90),ik('وتحضير العرض',96)],'للمستثمرين',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-21_reel_algeriaventure.mp4')
if 'muse' in what:
    render([scene_image(D+'mu_link.jpg',[ik('Muse',120),iw('يشارك اهتماماتك',86)],'مع إنستغرام وفيسبوك',dur=2.4),
            scene_image(D+'cd_tablet.jpg',[iw('مفعّلة',90),ik('تلقائيًا',110)],'للمستخدمين الجدد',dur=2.4),
            scene_image(D+'mu_link.jpg',[iw('للإعلانات؟',90),ik('31 مارس',110)],'حسب ميتا، ماشي قبل هاد التاريخ',dur=2.6),
            scene_image(D+'mu_switch.jpg',[iw('توقفها؟',90),ik('Interests',110)],'من الإعدادات، وفصّل الحسابات',dur=2.6),
            scene_outro(OUT,dur=2.4)], P+'2026-12-21_reel_muse.mp4')
if 'annaba' in what:
    render([scene_image(D+'an_wheel.jpg',[ik('300',130),iw('طفل',96)],'من 17 ولاية في عنابة',dur=2.4),
            scene_image(D+'an_hall.jpg',[iw('أول',80),ik('مسابقة وطنية',100)],'للمبرمجين المستقبليين',dur=2.4),
            scene_image(D+'cd_robot.jpg',[iw('برمجة',90),iw('روبوتيك',90),ik('و AI',110)],'بدات يوم الأحد 20 ديسمبر',dur=2.6),
            scene_image(D+'an_wheel.jpg',[iw('ولدك',90),ik('يصنع',110),iw('ولا يلعب؟',90)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-21_reel_annaba.mp4')
if 'stories' in what:
    story(D+'mu_link.jpg', P+'2026-12-21_story_1.jpg',
          [('الليلة على 20:00',80,WHITE,False),('ميزة جديدة تاع ميتا',84,INK,True),('مفعّلة وحدها… وكيفاش تطفيها',58,WHITE,False)],
          tag='جديد', cta='الريل الجاي في الصفحة')
    story(D+'cd_blocks.jpg', P+'2026-12-21_story_2.jpg',
          [('العطلة: ولادك',80,WHITE,False),('يلعبو ولا يتعلمو البرمجة؟',72,INK,True),('ردّ: يلعبو / يتعلمو',58,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
print('done', what)
