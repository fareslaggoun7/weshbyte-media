import sys; sys.path.insert(0,'REPO/studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P='REPO/media/2026-12-23/'; D='REPO/media/gen/2026-12-23/'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what = sys.argv[1:] or ['alerts','news','newsreel','carousel','gta','oran','stories']
if 'alerts' in what:
    render([scene_image(D+'al_bedside.jpg',[ik('إنذار طوارئ',96),iw('في تليفونك',88)],'من 2027 وبلا ما تسجل',dur=2.4),
            scene_image(D+'al_storm.jpg',[iw('يوصل لكل',86),ik('منطقة الخطر',96)],'عبر البث الخلوي Cell Broadcast',dur=2.4),
            scene_image(D+'al_hand.jpg',[iw('أندرويد',90),ik('تنبيهات الطوارئ',84)],'ابحث عليها في الإعدادات',dur=2.4),
            scene_image(D+'al_bedside.jpg',[iw('آيفون',90),ik('تنبيهات الحكومة',84)],'الإعدادات ثم الإشعارات، تحت خالص',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-23_reel_alerts_tip.mp4')
if 'news' in what:
    news_card(D+'cv_tower.jpg', P+'2026-12-23_news_coverage_3000.jpg', '3000 منطقة جديدة توصلها تغطية الهاتف النقال قبل آخر 2028', tag='اتصالات', source='الشروق والنهار', ai=True)
if 'newsreel' in what:
    render([scene_image(D+'cv_mountain.jpg',[ik('3000 منطقة',100),iw('جديدة',90)],'توصلها تغطية الهاتف النقال',dur=2.4),
            scene_image(D+'cv_build.jpg',[iw('قبل آخر',86),ik('2028',120)],'حسب وزير البريد قدام البرلمان',dur=2.4),
            scene_image(D+'cv_tower.jpg',[iw('المشروع اللول',84),ik('1245 من 1400',90)],'منطقة معزولة تغطات',dur=2.4),
            scene_image(D+'cv_5g.jpg',[ik('+20 مليون',100),iw('مشترك 5G',90)],'في الجزائر',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-23_reel_coverage_3000.mp4')
if 'carousel' in what:
    T=6
    carousel_cover(D+'ft_fibre.jpg', P+'2026-12-23_carousel_1.jpg', 'واش يتبدّل في الإنترنت تاعك في 2027؟', tag='2027', sub='اسحب باش تشوف', ai=True)
    carousel_point(D+'ft_fibre.jpg', P+'2026-12-23_carousel_2.jpg', 1, 'الفيبر يعوض النحاس', 'الهجرة تكمل في 2027 حسب Algérie Brèves News', 2, T, ai=True)
    carousel_point(D+'cv_5g.jpg', P+'2026-12-23_carousel_3.jpg', 2, '5G في كامل الوطن', 'تعميم الجيل الخامس في 2027، حسب نفس المصدر.', 3, T, ai=True)
    carousel_point(D+'ft_cable.jpg', P+'2026-12-23_carousel_4.jpg', 3, 'الكابل البحري Medusa', 'يدخل الخدمة في 2027، حسب نفس المصدر.', 4, T, ai=True)
    carousel_point(D+'ft_dish.jpg', P+'2026-12-23_carousel_5.jpg', 4, 'بوغزول', 'موقع احتياطي للاتصالات الفضائية في النصف الثاني من 2027.', 5, T, ai=True)
    carousel_cta(D+'ft_fibre.jpg', P+'2026-12-23_carousel_6.jpg', 'تابع واش بايت', 'باش يوصلك كل جديد', ai=True)
if 'gta' in what:
    render([scene_image(D+'gt_city2.jpg',[iw('أكثر لعبة',86),ik('GTA VI',120)],'قلبو عليها في Google في 2026',dur=2.4),
            scene_image(D+'gt_neon.jpg',[iw('الثانية',86),ik('Pokémon Pokopia',76)],'حسب Google Year in Search',dur=2.4),
            scene_image(D+'gt_car2.jpg',[iw('الثالثة',86),ik('Forza Horizon 6',80)],'عبر العالم',dur=2.4),
            scene_image(D+'gt_glow.jpg',[ik('GTA VI',110),iw('ولا Forza؟',90)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-23_reel_gta_search.mp4')
if 'oran' in what:
    render([scene_image(D+'or_sea2.jpg',[ik('وهران',110),iw('المرتبة 16 عالميا',84)],'في سرعة إنترنت الموبايل',dur=2.4),
            scene_image(D+'or_trail.jpg',[iw('حسب',86),ik('مؤشر Ookla',96)],'كيما قال الوزير قدام البرلمان',dur=2.4),
            scene_image(D+'or_speed2.jpg',[iw('جرّب عندك',86),ik('Speedtest',100)],'وعطينا الرقم تاعك',dur=2.4),
            scene_image(D+'or_trail.jpg',[iw('فوق 100',90),ik('ولا تحت؟',96)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-23_reel_oran_speed.mp4')
if 'stories' in what:
    story(D+'cv_mountain.jpg', P+'2026-12-23_story_1.jpg',
          [('الليلة على 19:00',80,WHITE,False),('3000 منطقة جديدة في التغطية',70,INK,True),('منطقتك فيهم؟',60,WHITE,False)],
          tag='جديد', cta='الريل الجاي في الصفحة')
    story(D+'gt_neon.jpg', P+'2026-12-23_story_2.jpg',
          [('سؤال سريع',80,WHITE,False),('تستنى GTA VI؟',84,INK,True),('ردّ: إيه / لا',60,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
print('done', what)
