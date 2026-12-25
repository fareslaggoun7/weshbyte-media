REPO='/home/claude/weshbyte-media/'
import sys; sys.path.insert(0,REPO+'studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P=REPO+'media/2026-12-25/'; D=REPO+'media/gen/2026-12-25/'; O=REPO+'media/gen/'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what = sys.argv[1:]
if 'steam' in what:
    render([scene_image(D+'st_desk.jpg',[ik('Steam',120),iw('تخفيضات الشتاء',84)],'راهي شغالة دركا',dur=2.4),
            scene_image(D+'st_room.jpg',[iw('تكمل',90),ik('4 جانفي',110)],'على 19:00 بتوقيت الجزائر',dur=2.4),
            scene_image(O+'2026-12-23/gt_glow.jpg',[iw('لعبة تستنى',86),ik('سومها ينقص؟',96)],'هذا هو الوقت',dur=2.4),
            scene_image(D+'st_desk.jpg',[iw('اشريت حاجة',86),ik('ولا مازال؟',100)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-25_reel_steam_sale.mp4')
if 'news' in what:
    news_card(D+'hp_racks.jpg', P+'2026-12-25_news_hpc_ia.jpg', 'أول منصة وطنية للحوسبة الفائقة والذكاء الاصطناعي تتفتح في الجزائر', tag='ذكاء اصطناعي', source='سهم ميديا وشينخوا', ai=True)
if 'carousel' in what:
    T=5
    carousel_cover(D+'cr_circuit.jpg', P+'2026-12-25_carousel_1.jpg', '3 أخبار على الذكاء الاصطناعي في الجزائر', tag='هاد الشهر', sub='اسحب باش تشوف', ai=True)
    carousel_point(D+'hp_gpu.jpg', P+'2026-12-25_carousel_2.jpg', 1, 'منصة HPC-IA', 'تفتحت يوم 24 ديسمبر بـ16 معالج GPU.', 2, T, ai=True)
    carousel_point(D+'cr_chips.jpg', P+'2026-12-25_carousel_3.jpg', 2, 'الذكاء الاصطناعي السيادي', 'يتفتح مطلع 2027، والبنية جاهزة بأكثر من 85% حسب الوزير.', 3, T, ai=True)
    carousel_point(D+'cr_hall.jpg', P+'2026-12-25_carousel_4.jpg', 3, 'منظمة WAICO', 'الجزائر شاركت في أول اجتماع لمجلسها.', 4, T, ai=True)
    carousel_cta(D+'cr_circuit.jpg', P+'2026-12-25_carousel_5.jpg', 'وين تحبو يخدم أول؟', 'في القراية ولا في الصحة؟ وتابع واش بايت', ai=True)
if 'story1' in what:
    story(D+'sd_rooftop.jpg', P+'2026-12-25_story_1.jpg',
          [('سؤال سريع',80,WHITE,False),('الريزو عندك اليوم؟',76,INK,True),('مليح ولا ثقيل؟',64,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
if 'story2' in what:
    story(D+'as_car2.jpg', P+'2026-12-25_story_2.jpg',
          [('الليلة على 20:00',80,WHITE,False),('سيارة ذاتية القيادة جزائرية',60,INK,True),('شوفوها في الريل',64,WHITE,False)],
          tag='جديد', cta='ما تفوتوش الريل')
if 'newsreel' in what:
    render([scene_image(D+'hp_gpu.jpg',[ik('16 معالج',110),iw('للذكاء الاصطناعي في الجزائر',68)],'منصة HPC-IA في CERIST',dur=2.4),
            scene_image(D+'hp_racks.jpg',[iw('تفتحت',90),ik('24 ديسمبر',100)],'دشّنها وزير التعليم العالي',dur=2.4),
            scene_image(D+'cr_chips.jpg',[iw('وراح توصل',86),ik('مئات المعالجات',88)],'في الشهور الجاية',dur=2.4),
            scene_image(D+'cr_hall.jpg',[iw('للطلبة',90),ik('ولا للباحثين؟',96)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-25_reel_hpc_ia.mp4')
if 'ascar' in what:
    render([scene_image(D+'as_car2.jpg',[iw('سيارة ذاتية القيادة',76),ik('ASCAR',120)],'تعرضت البارح في CERIST',dur=3.0),
            scene_image(D+'as_drone.jpg',[iw('ومعاها جهاز',84),ik('يكشف الدرون',96)],'ويتبعها، اسمو NaviDrone',dur=3.0),
            scene_image(D+'cr_circuit.jpg',[iw('تثق تركب',86),ik('بلا سايق؟',100)],'قولولنا في الكومنتير',dur=3.0),
            scene_outro(OUT,dur=3.0)], P+'2026-12-25_reel_ascar.mp4')
if 'slow' in what:
    render([scene_image(D+'sd_phone.jpg',[iw('الريزو ثقيل؟',90),ik('جرّب هاذو',100)],'حسب صفحات المساعدة الرسمية',dur=2.4),
            scene_image(D+'sd_window.jpg',[iw('الخطوة 1',80),ik('طفي الداتا وشعلها',80)],'من الإعدادات',dur=2.4),
            scene_image(D+'sd_phone.jpg',[iw('الخطوة 2',80),ik('Mode avion',100)],'15 ثانية، ومن بعد طفيه',dur=2.4),
            scene_image(D+'sd_rooftop.jpg',[iw('الخطوة 3',80),ik('اخرج لبلاصة مفتوحة',76)],'وإذا بقى، عيّط للأوبيراتور',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-25_reel_slow_data.mp4')
print('done', what)
