REPO='/home/claude/weshbyte-media/'
import sys; sys.path.insert(0,REPO+'studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P=REPO+'media/2027-01-01/'; D=REPO+'media/gen/2027-01-01/'; Y31=REPO+'media/gen/2026-12-31/'
import os; os.makedirs(P,exist_ok=True)
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what=sys.argv[1:]
if 'whatsapp' in what:
    render([scene_image(D+'wa_dawn.jpg',[iw('عام جديد',96),ik('احمي واتساب',96)],'في 30 ثانية',dur=2.0),
            scene_image(D+'wa_lock.jpg',[iw('التحقق',96),ik('بخطوتين',110)],'من الإعدادات ثم الحساب',dur=2.0),
            scene_image(D+'wa_cafe.jpg',[iw('دير رمز',96),ik('6 أرقام',110)],'وزيد إيمايل باش تبدّلو إذا نسيتو',dur=2.0),
            scene_image(D+'wa_dawn.jpg',[iw('حتى واحد',96),ik('ما يسجّل حسابك',84)],'في تليفون آخر بلا الرمز',dur=2.0),
            scene_image(D+'wa_lock.jpg',[iw('شعّلتو ولا مازال؟',80),ik('قولولنا',110)],'في الكومنتير',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2027-01-01_reel_whatsapp_2step.mp4')
if 'news' in what:
    news_card(D+'pay_tap2.jpg', P+'2027-01-01_news_10pct.jpg', 'التاجر اللي زبائنو يخلّصوه إلكترونياً يربح 10% في الضريبة', tag='قانون المالية', source='الشروق', ai=True)
if 'carousel' in what:
    T=6
    carousel_cover(D+'ca_cover2.jpg', P+'2027-01-01_carousel_1.jpg', 'جانفي 2027', tag='مواعيد', sub='5 مواعيد رقمية تهمك', ai=True)
    carousel_point(D+'pay_tap2.jpg', P+'2027-01-01_carousel_2.jpg', 1, 'من 1 جانفي: 10% للتاجر', 'التاجر اللي يتحصّل 50% على الأقل من مداخيلو بالدفع الإلكتروني ينقص 10% من الضريبة، حتى نهاية 2028.', 2, T, ai=True)
    carousel_point(D+'ca_pos.jpg', P+'2027-01-01_carousel_3.jpg', 2, 'من 1 جانفي: برنامج الصندوق', 'اللي يسجّل المبيعات في برنامج ولا نظام صندوق، لازم يقدّم التزام المصمّم ولا شهادة وقت المراقبة الجبائية.', 3, T, ai=True)
    carousel_point(D+'ex_desk.jpg', P+'2027-01-01_carousel_4.jpg', 3, 'من 4 جانفي: تسجيل الأحرار', 'البيام والباك 2027 أونلاين حتى 2 فيفري، بلا ملف ورقي، والدفع بالبطاقة الذهبية ولا البنكية.', 4, T, ai=True)
    carousel_point(D+'ca_ledger.jpg', P+'2027-01-01_carousel_5.jpg', 4, '31 جانفي: المستفيد الحقيقي', 'آخر أجل باش الشركات التجارية تأكّد معلومات المستفيدين الحقيقيين، عن بعد في بوابة سجل كوم.', 5, T, ai=True)
    carousel_point(Y31+'t7_phone.jpg', P+'2027-01-01_carousel_6.jpg', 5, 'من 6 حتى 9 جانفي: لاس فيغاس', 'أكبر معرض تقنية في العام يفتح أبوابو، ونجيبولكم الجديد تاعو. سجّلها وتابع واش بايت.', 6, T, ai=True)
if 'bac' in what:
    render([scene_image(D+'ex_desk.jpg',[iw('الأحرار تاع',90),ik('البيام والباك',96)],'التسجيل يبدا الاثنين 4 جانفي',dur=2.0),
            scene_image(D+'pay_glass.jpg',[iw('حتى',96),ik('2 فيفري',110)],'كامل أونلاين، بلا ملف ورقي',dur=2.0),
            scene_image(D+'pay_tap2.jpg',[iw('الحقوق',96),ik('تتخلّص إلكترونياً',84)],'بالبطاقة الذهبية ولا البنكية',dur=2.0),
            scene_image(D+'ca_ledger.jpg',[iw('ترفض الطلب؟',90),ik('صحّح قبل 9 فيفري',80)],'في نفس المنصة',dur=2.0),
            scene_image(D+'ex_desk.jpg',[iw('حاضر ولا مازال؟',84),ik('بارطاجيها',100)],'مع اللي راهو يعاود حر',dur=2.0),
            scene_outro(OUT,dur=2.0)], P+'2027-01-01_reel_bem_bac.mp4')
if 'story1' in what:
    story(D+'pay_glass.jpg', P+'2027-01-01_story_1.jpg',
          [('سؤال سريع',80,WHITE,False),('تخلّص بالكارطة',64,INK,True),('ولا بالكاش؟',64,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
if 'story2' in what:
    story(D+'ca_pos.jpg', P+'2027-01-01_story_2.jpg',
          [('الليلة على 19:00',80,WHITE,False),('شكون يربح 10%؟',72,INK,True),('قانون المالية 2027',60,WHITE,False)],
          tag='جديد', cta='ما تفوتوش الريل')
if 'newsreel' in what:
    render([scene_image(D+'pay_tap2.jpg',[iw('التاجر يربح',90),ik('10% في الضريبة',90)],'إذا زبائنو خلّصوه إلكترونياً',dur=2.4),
            scene_image(D+'ca_pos.jpg',[iw('الشرط',96),ik('50% على الأقل',96)],'من المداخيل بالدفع الإلكتروني',dur=2.4),
            scene_image(D+'pay_glass.jpg',[iw('من اليوم',96),ik('حتى نهاية 2028',90)],'حسب الشروق، قانون المالية 2027',dur=2.4),
            scene_image(D+'ca_ledger.jpg',[iw('جهاز الدفع في كل حانوت',70),ik('ولا الكاش أسهل؟',84)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2027-01-01_reel_10pct.mp4')
if 'tiktok' in what:
    render([scene_image(Y31+'ny_sky.jpg',[iw('My 2026 exit song',80),ik('ترند تيك توك',96)],'أغنية تختم بيها عامك',dur=2.4),
            scene_image(D+'tt_phone.jpg',[iw('اكتبها',96),ik('في البحث',110)],'والخوارزمية تختارلك أغنية',dur=2.4),
            scene_image(D+'tt_prints2.jpg',[iw('ركّبها',96),ik('مع صورك',110)],'تاع العام اللي فات',dur=2.4),
            scene_image(Y31+'ny_balcony.jpg',[iw('أغنيتك',96),ik('فرحانة ولا حزينة؟',80)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2027-01-01_reel_exit_song.mp4')
print('done',what)
