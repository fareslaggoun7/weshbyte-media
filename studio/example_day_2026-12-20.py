import sys; sys.path.insert(0,'REPO/studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P='/mnt/project-files/weshbyte/posts/2026-12-20/'; D='REPO/media/gen/2026-12-20/'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what = sys.argv[1:] or ['news','carousel','unreal','family','ea','stories']
if 'news' in what:
    news_card(D+'wai_hall.jpg', P+'2026-12-20_news_waico.jpg', 'الجزائر في أول دورة لمجلس منظمة التعاون العالمي للذكاء الاصطناعي', tag='ذكاء اصطناعي', source='الشروق أونلاين', ai=True)
if 'carousel' in what:
    carousel_cover(D+'fl_sofa.jpg', P+'2026-12-20_carousel_1.jpg', 'عطلة 16 يوم والتيليفون في يد الذراري؟', tag='عطلة الشتاء', sub='نظّموه بـ Family Link', ai=True)
    carousel_point(D+'fl_hand.jpg', P+'2026-12-20_carousel_2.jpg', 1, 'واش تحتاج', 'حساب Google ليك، وتيليفون أندرويد 6.0 ولا أحدث للطفل. iPhone تاع الطفل ما يتراقبش بـ Family Link.', 2, 6, ai=True)
    carousel_point(D+'st_living.jpg', P+'2026-12-20_carousel_3.jpg', 2, 'نزّل Family Link', 'في تيليفونك، وزيد حساب الطفل ولا اصنعلو حساب جديد.', 3, 6, ai=True)
    carousel_point(D+'fl_room.jpg', P+'2026-12-20_carousel_4.jpg', 3, 'وقت الشاشة', 'حدّ يومي، برنامج لكل نهار، ووقت النوم.', 4, 6, ai=True)
    carousel_point(D+'fl_hourglass.jpg', P+'2026-12-20_carousel_5.jpg', 4, 'التطبيقات', 'تمنع ولا تسمح، وتوافق على التحميلات والمشتريات من Google Play.', 5, 6, ai=True)
    carousel_cta(D+'fl_sofa.jpg', P+'2026-12-20_carousel_6.jpg', 'احفظ البوست', 'وبارطاجيه مع الوالدين', ai=True)
if 'unreal' in what:
    render([scene_image(D+'ue_desk.jpg',[iw('تحب',80),iw('تصنع',90),ik('لعبة؟',120)],'Unreal Engine 5.9 سهّلها',dur=2.3),
            scene_image(D+'ue_keys.jpg',[iw('دخلك أقل من',80),ik('10 مليون $',100)],'في 12 شهر؟',dur=2.6),
            scene_image(D+'ue_desk.jpg',[iw('ما تحتاجش',90),ik('seat license',100)],'من 10 ديسمبر',dur=2.4),
            scene_image(D+'ea_pad.jpg',[iw('الـ royalties',80),ik('5%',120)],'بعد أول مليون دولار، كيما قبل',dur=2.6),
            scene_outro(OUT,dur=2.4)], P+'2026-12-20_reel_unreal.mp4')
if 'family' in what:
    render([scene_image(D+'fl_blanket.jpg',[iw('عطلة',80),ik('16 يوم',110),iw('والتيليفون؟',90)],'3 إعدادات تريّحك',dur=2.3),
            scene_image(D+'fl_hourglass.jpg',[ik('1',120),iw('حدّ يومي',96)],'لوقت الشاشة',dur=2.2),
            scene_image(D+'fl_bedside.jpg',[ik('2',120),iw('وقت النوم',96)],'التيليفون يتقفل وحدو',dur=2.2),
            scene_image(D+'fl_hand.jpg',[ik('3',120),iw('توافق',90),iw('على التطبيقات',80)],'قبل ما تتنزّل',dur=2.4),
            scene_image(D+'fl_room.jpg',[ik('Family Link',100),iw('مجاني',90)],'الخطوات كاملة في بوست اليوم',dur=2.3),
            scene_outro(OUT,dur=2.4)], P+'2026-12-20_reel_familylink.mp4')
if 'ea' in what:
    render([scene_image(D+'ea_stadium.jpg',[ik('EA',130),iw('رايحة',90),iw('لمجموعة جديدة',80)],'تاع FC و The Sims',dur=2.4),
            scene_image(D+'ea_tower.jpg',[ik('Savvy Entertainment',80)],'أعلنها صندوق PIF يوم 16 ديسمبر',dur=2.6),
            scene_image(D+'ea_pad.jpg',[iw('مع',70,400),ik('Scopely',100),iw('و ESL FACEIT',80)],'الشركات تحافظ على هويتها',dur=2.6),
            scene_image(D+'ea_stadium.jpg',[iw('على FC؟',90),ik('حتى تغيير',100),iw('معلن',90)],'والتنفيذ على مراحل',dur=2.6),
            scene_outro(OUT,dur=2.4)], P+'2026-12-20_reel_ea.mp4')
if 'stories' in what:
    story(D+'st_living.jpg', P+'2026-12-20_story_1.jpg',
          [('الليلة على 19:00',80,WHITE,False),('3 حوايج في تيليفون ولدك',80,INK,True),('قبل ما يدّيه في العطلة',62,WHITE,False)],
          tag='جديد', cta='فيديو جديد في الصفحة')
    story(D+'fl_hourglass.jpg', P+'2026-12-20_story_2.jpg',
          [('قداه يقعد ولدك',80,WHITE,False),('على التيليفون؟',96,INK,True),('أقل من 2 سوايع / أكثر',60,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
print('done', what)
