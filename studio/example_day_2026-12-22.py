import sys; sys.path.insert(0,'REPO/studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P='REPO/media/2026-12-22/'; D='REPO/media/gen/2026-12-22/'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what = sys.argv[1:] or ['yt','news','newsreel','carousel','relizane','ai','stories']
if 'yt' in what:
    render([scene_image(D+'yt_cafe.jpg',[ik('الفورفي',110),iw('يخلاص بكري؟',90)],'YouTube هو السبب في بزاف الحالات',dur=2.4),
            scene_image(D+'yt_toggle.jpg',[iw('شعّل',90),ik('Data saver',100)],'ادخل لـ Video quality preferences',dur=2.4),
            scene_image(D+'yt_cafe.jpg',[iw('خلّي الجودة',86),ik('Auto',110)],'الجودة اليدوية تلغي Data saver',dur=2.4),
            scene_image(D+'yt_headphones.jpg',[iw('بودكاست؟',90),ik('144p',120)],'الصوت هو المهم',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-22_reel_youtube_data.mp4')
if 'news' in what:
    news_card(D+'oo_router2.jpg', P+'2026-12-22_news_ooredoo_pro.jpg', 'عرض جديد من Ooredoo للمؤسسات الصغيرة: بوكس 5G مع حماية واستضافة', tag='اتصالات', source='Ooredoo Algérie', ai=True)
if 'newsreel' in what:
    render([scene_image(D+'oo_router2.jpg',[iw('بيزنس صغير؟',90),ik('Box 5G',110)],'Ooredoo جابت «Pro Connect Plus»',dur=2.4),
            scene_image(D+'oo_padlock.jpg',[iw('حماية',90),ik('Fortinet',100)],'مدمجة في الـBox',dur=2.4),
            scene_image(D+'oo_servers.jpg',[iw('استضافة',90),ik('Ayrade',100)],'مواقع، تطبيقات وإيميل احترافي',dur=2.4),
            scene_image(D+'oo_shop.jpg',[iw('السعر؟',90),ik('مازال',100)],'البيان ما ذكرش الأسعار',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-22_reel_ooredoo_pro.mp4')
if 'carousel' in what:
    T=8
    carousel_cover(D+'cr_dunes.jpg', P+'2026-12-22_carousel_1.jpg', '6 أخبار تقنية جزائرية علّمو 2026', tag='حصاد العام', sub='اسحب باش تشوف', ai=True)
    carousel_point(D+'oo_servers.jpg', P+'2026-12-22_carousel_2.jpg', 1, 'IPv6', 'دخل الخدمة رسميًا في الجزائر.', 2, T, ai=True)
    carousel_point(D+'cr_fibre.jpg', P+'2026-12-22_carousel_3.jpg', 2, 'الألياف العابرة للصحراء', 'القسم الجزائري كمل: 2,632 كلم.', 3, T, ai=True)
    carousel_point(D+'cr_mast.jpg', P+'2026-12-22_carousel_4.jpg', 3, 'Mobilis 5G', 'أكثر من 3,500 موقع من 11,000 وزيادة.', 4, T, ai=True)
    carousel_point(D+'cr_drone.jpg', P+'2026-12-22_carousel_5.jpg', 4, 'درون صُنع محلي', 'أول رخصة وطنية لصناعة الدرون لـ CRTI SKY-TEC.', 5, T, ai=True)
    carousel_point(D+'cr_terminal_top.jpg', P+'2026-12-22_carousel_6.jpg', 5, 'الدفع بالبطاقة CIB', 'BNA و BEA رفعو سقف الدفع.', 6, T, ai=True)
    carousel_point(D+'cr_gavel.jpg', P+'2026-12-22_carousel_7.jpg', 6, 'ARPCE', 'غرامات بـ 411 مليون دج على المتعاملين الثلاثة.', 7, T, ai=True)
    carousel_cta(D+'cr_dunes.jpg', P+'2026-12-22_carousel_8.jpg', 'سجّلها وشاركها', 'واش تستنى في 2027؟', ai=True)
if 'relizane' in what:
    render([scene_image(D+'rz_mast.jpg',[ik('غليزان',110),iw('5 محطات 4G',90)],'جداد تاع Algérie Télécom',dur=2.4),
            scene_image(D+'rz_village.jpg',[iw('جديوية',86),iw('مازونة',86),ik('الحمري',100)],'وسيدي امحمد بن عودة',dur=2.4),
            scene_image(D+'rz_lines.jpg',[ik('+600',120),iw('مشترك لكل محطة',84)],'يعني 3,000 مشترك جدد',dur=2.4),
            scene_image(D+'rz_mast.jpg',[iw('في الولاية',86),ik('51,078',110)],'مستعمل 4G حسب Algérie Télécom',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-22_reel_relizane_4g.mp4')
if 'ai' in what:
    render([scene_image(D+'ai_room.jpg',[ik('مسلسلات AI',96),iw('بالدارجة',90)],'ملايين المشاهدات على TikTok',dur=2.6),
            scene_image(D+'ai_phone.jpg',[iw('TikTok يفرض',86),ik('label',110)],'على كل فيديو AI واقعي',dur=2.6),
            scene_image(D+'ai_toggle2.jpg',[iw('More options',76),ik('AI-generated content',66)],'شعّل الخيار قبل ما تنشر',dur=2.6),
            scene_image(D+'ai_room.jpg',[iw('الوصول؟',90),ik('ما ينقصش',96)],'إذا الفيديو يحترم القوانين',dur=2.6),
            scene_outro(OUT,dur=2.6)], P+'2026-12-22_reel_ai_darja.mp4')
if 'stories' in what:
    story(D+'cr_mast.jpg', P+'2026-12-22_story_1.jpg',
          [('سؤال سريع',80,WHITE,False),('جرّبت 5G ولا مازال؟',80,INK,True),('ردّ: إيه، تطير / مازال ما وصلتش',54,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
    story(D+'ai_room.jpg', P+'2026-12-22_story_2.jpg',
          [('الليلة على 20:30',80,WHITE,False),('مسلسلات AI بالدارجة',80,INK,True),('واش لازم تعرف قبل ما دير وحدة',56,WHITE,False)],
          tag='جديد', cta='الريل الجاي في الصفحة')
print('done', what)
