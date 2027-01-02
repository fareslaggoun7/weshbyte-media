REPO='/home/claude/weshbyte-media/'
import sys; sys.path.insert(0,REPO+'studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P=REPO+'media/2027-01-02/'; D=REPO+'media/gen/2027-01-02/'; Y1=REPO+'media/gen/2027-01-01/'
import os; os.makedirs(P,exist_ok=True)
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what=sys.argv[1:]
if 'linked' in what:
    render([scene_image(D+'ld_laptop2.jpg',[iw('كاين واحد داخل',86),ik('لواتساب تاعك؟',96)],'من كمبيوتر ولا تليفون آخر',dur=2.0),
            scene_image(D+'ld_tap.jpg',[iw('أندرويد',96),ik('الأجهزة المرتبطة',84)],'من القائمة اللي فوق',dur=2.0),
            scene_image(D+'dt_phone.jpg',[iw('آيفون',96),ik('الإعدادات',100)],'ثم الأجهزة المرتبطة',dur=2.0),
            scene_image(D+'ld_tap.jpg',[iw('جهاز ما تعرفوش؟',84),ik('سجّل الخروج',96)],'اضغط عليه ونحّيه',dur=2.0),
            scene_image(Y1+'wa_lock.jpg',[iw('لقيت جهاز غريب',84),ik('ولا كلش نظيف؟',90)],'قولولنا في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2027-01-02_reel_linked_devices.mp4')
if 'news' in what:
    news_card(D+'ap_stamp.jpg', P+'2027-01-02_news_apostille.jpg', 'الأبوستيل ولّى يشمل وثائق كامل الوزارات', tag='رقمنة', source='وزارة الخارجية', ai=True)
if 'carousel' in what:
    T=5
    carousel_cover(D+'cr_city.jpg', P+'2027-01-02_carousel_1.jpg', 'الأنترنت في الجزائر', tag='أرقام', sub='بالأرقام، اسحب', ai=True)
    carousel_point(D+'cr_tower.jpg', P+'2027-01-02_carousel_2.jpg', 1, '56.76 مليون خط موبايل', 'في نهاية جوان 2026: موبيليس 23.16 مليون، جيزي 18.03 مليون، أوريدو 15.57 مليون.', 2, T, ai=True)
    carousel_point(D+'dt_phone.jpg', P+'2027-01-02_carousel_3.jpg', 2, '12.79 جيغا في الشهر', 'لكل اشتراك أنترنت موبايل في الربع الثاني 2026، مقابل 9.47 جيغا عام قبل.', 3, T, ai=True)
    carousel_point(D+'cr_fibre.jpg', P+'2027-01-02_carousel_4.jpg', 3, '7.2 مليون اشتراك ثابت', 'في ديسمبر 2026 حسب الوزير، منهم أكثر من 4.4 مليون بالألياف البصرية.', 4, T, ai=True)
    carousel_point(D+'dt_cafe.jpg', P+'2027-01-02_carousel_5.jpg', 4, 'الجيل الخامس في كامل الولايات', 'أوريدو تقول شبكتها موجودة في كامل الولايات من مارس 2026. سجّلها وتابع واش بايت.', 5, T, ai=True)
if 'story1' in what:
    story(D+'cr_fibre.jpg', P+'2027-01-02_story_1.jpg',
          [('سؤال سريع',80,WHITE,False),('موبايل ولا فيبر؟',64,INK,True),('واش تستعمل في الدار؟',60,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
if 'story2' in what:
    story(D+'dt_phone.jpg', P+'2027-01-02_story_2.jpg',
          [('الليلة على 21:30',80,WHITE,False),('شحال تصرف داتا؟',72,INK,True),('في الشهر',64,WHITE,False)],
          tag='جديد', cta='ما تفوتوش الريل')
if 'newsreel' in what:
    render([scene_image(D+'ap_stamp.jpg',[iw('وثيقة للخارج؟',86),ik('الأبوستيل',110)],'من 1 جانفي لكامل الوزارات',dur=2.4),
            scene_image(D+'ld_laptop2.jpg',[iw('الطلب',96),ik('أونلاين',110)],'في المنصة الرقمية الوطنية',dur=2.4),
            scene_image(D+'ap_travel.jpg',[iw('ولا روح',90),ik('للإدارة',110)],'اللي أصدرت الوثيقة',dur=2.4),
            scene_image(D+'ap_stamp.jpg',[iw('المنصة ولا الشباك؟',80),ik('واش تختار؟',96)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2027-01-02_reel_apostille.mp4')
if 'robot' in what:
    render([scene_image(D+'rb_ball2.jpg',[iw('Optimus Gen 3',84),ik('يلعب الكورة',96)],'في فيديو نشرتو الشركة',dur=2.0),
            scene_image(D+'rb_sofa.jpg',[iw('زوج روبوات',90),ik('يهزو كنبة',100)],'في مستودع',dur=2.0),
            scene_image(D+'rb_groc.jpg',[iw('ويرتّب',96),ik('المشتريات',100)],'في صناديق',dur=2.0),
            scene_image(D+'rb_ball2.jpg',[iw('الشركة تقول',86),ik('بلا تحكم عن بعد',84)],'وفي 2024 استعملت روبوات متحكم فيهم',dur=2.0),
            scene_image(D+'rb_sofa.jpg',[iw('تصدّق',96),ik('ولا لا؟',110)],'قولولنا في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2027-01-02_reel_optimus.mp4')
if 'data' in what:
    render([scene_image(D+'dt_phone.jpg',[iw('شحال تصرف',90),ik('داتا في الشهر؟',90)],'المتوسط في الجزائر',dur=2.0),
            scene_image(D+'dt_cafe.jpg',[iw('12.79 جيغا',100),ik('لكل اشتراك',100)],'أنترنت موبايل، الربع الثاني 2026',dur=2.0),
            scene_image(D+'cr_tower.jpg',[iw('عام قبل',96),ik('9.47 جيغا',100)],'يعني زيادة 35%',dur=2.0),
            scene_image(D+'cr_city.jpg',[iw('54.74 مليون',96),ik('اشتراك أنترنت موبايل',76)],'حسب سلطة الضبط',dur=2.0),
            scene_image(D+'dt_phone.jpg',[iw('وانتا؟',96),ik('تحت ولا فوق؟',90)],'كتب رقمك في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2027-01-02_reel_data_average.mp4')
print('done',what)
