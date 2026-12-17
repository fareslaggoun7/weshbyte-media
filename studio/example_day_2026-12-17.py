import sys; sys.path.insert(0,'REPO/studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P='/mnt/project-files/weshbyte/posts/2026-12-17/'; D='/home/claude/weshbyte-media/media/gen/2026-12-17/'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what = sys.argv[1:] or ['news','carousel','eda','ai','xiaomi','stories']
if 'news' in what:
    news_card(D+'caary_laptop2.jpg', P+'2026-12-17_news_caary.jpg', 'CAAR تطلق CAARy: اشكي وتابع شكواك أونلاين', tag='تأمين', source='CAAR', ai=True)
if 'carousel' in what:
    carousel_cover(D+'g5_tower.jpg', P+'2026-12-17_carousel_1.jpg', 'الجيل الخامس عند موبيليس: وين وصل؟', tag='5G', sub='الأرقام الرسمية لموبيليس', ai=True)
    carousel_point(D+'g5_antenna.jpg', P+'2026-12-17_carousel_2.jpg', 1, 'أكثر من 3500 موقع 5G', 'من أصل أكثر من 11 ألف موقع في شبكة موبيليس، حسب الأرقام اللي أعلنتها الشركة في نوفمبر 2026.', 2, 5, ai=True)
    carousel_point(D+'g5_desert.jpg', P+'2026-12-17_carousel_3.jpg', 2, 'تغطية فوق 35% من التراب الوطني', 'حسب معايير سلطة الضبط ARPCE، وموبيليس تستعمل نطاق 2.6 غيغاهرتز اللي يخدم للـ4G وللـ5G.', 3, 5, ai=True)
    carousel_point(D+'g5_phone2.jpg', P+'2026-12-17_carousel_4.jpg', 3, 'فعّل الـ5G من تطبيق Mobilis Care', 'فيه تشوف رصيدك واستهلاكك، تعبّي، تخلّص الفاتورة، تختار العرض وتفعّل الـ5G. لازم تيليفون يدعم الـ5G.', 4, 5, ai=True)
    carousel_cta(D+'g5_tower.jpg', P+'2026-12-17_carousel_5.jpg', 'الهدف المعلن: مدينة على الأقل في كل ولاية', 'تابع واش بايت باش يوصلك الجديد', ai=True)
if 'eda' in what:
    render([scene_image(D+'eda_card2.jpg',[iw('بدّلت',90),iw('الولاية؟',100),ik('البطاقة الذهبية',100)],'بدّل البريد اللي تستلم فيه بطاقتك',dur=3.4),
            scene_image(D+'eda_post2.jpg',[iw('بلا',80),iw('ما',70,400),iw('تروح',80),ik('للبريد',110)],'كلش من حسابك في ECCP',dur=3.2),
            scene_image(D+'eda_map2.jpg',[iw('ادخل',80),iw('لحسابك',80),iw('في',70,400),ik('ECCP',110)],'ومن بعد Commande Carte Edahabia',dur=3.6),
            scene_image(D+'eda_map2.jpg',[iw('اضغط',80),iw('على',70,400),ik('تغيير مكتب التسليم',90)],'Changer de bureau de livraison',dur=3.6),
            scene_stripe_title([w('مفيدة',90),w('لكل',70,400),w('واحد',80),w('بدّل السكنى',110,800,I,G)],'بعثها لصاحبك اللي راهو يستنى بطاقتو',dur=3.0),
            scene_outro(OUT)], P+'2026-12-17_reel_edahabia.mp4')
if 'ai' in what:
    render([scene_image(D+'ai_phone.jpg',[iw('هاد',80),iw('الفيديو',90),ik('حقيقي؟',120)],'قبل ما تشاركو، شوف هادو',dur=3.0),
            scene_image(D+'ai_hands.jpg',[iw('شوف',80),ik('اليدين',110),iw('والأصابع',90)],'أصابع زايدة ولا يذوبو في الحوايج',dur=3.4),
            scene_image(D+'ai_lens.jpg',[iw('اقرا',80),ik('الكتابة',110)],'لافتات مخلطة ولا حروف بلا معنى',dur=3.2),
            scene_image(D+'ai_phone.jpg',[iw('ركّز في',80),ik('الحركة',110),iw('والظلال',90)],'حوايج تختفي، فيزياء غالطة، قطعات سريعة بزاف',dur=3.6),
            scene_stripe_title([w('وين',80,400),w('خرج',80),w('الفيديو',90),w('أول مرة؟',110,800,I,G)],'دوّر على المصدر قبل ما تصدّق',dur=3.2),
            scene_outro(OUT)], P+'2026-12-17_reel_aivideo.mp4')
if 'xiaomi' in what:
    render([scene_image(D+'xi_phone.jpg',[iw('Xiaomi 18',100),iw('فيه',70,400),ik('جوج كاميرات',100),iw('200 ميغا',100)],'الرئيسية والزوم البيريسكوب 3.2x',dur=3.6),
            scene_image(D+'xi_battery.jpg',[iw('بطارية',90),ik('7250 mAh',120)],'شحن 100 واط بالسلك و50 واط بلا سلك',dur=3.4),
            scene_image(D+'xi_night.jpg',[iw('شاشة',90),ik('6.4 بوصة',110)],'ومعالج Snapdragon 8 Elite Gen 6',dur=3.2),
            scene_stripe_title([w('السعر',80,400),w('في الصين',90),w('5499 يوان',110,800,I,G)],'حوالي 820 دولار، وسعر الجزائر مازال ما خرجش',dur=3.6),
            scene_outro(OUT)], P+'2026-12-17_reel_xiaomi18.mp4')
if 'stories' in what:
    story(D+'caary_phone.jpg', P+'2026-12-17_story_1.jpg',
          [('CAAR أطلقت CAARy',84,WHITE,False),('اشكي وتابع شكواك',72,WHITE,False),('من التيليفون',92,INK,True)],
          tag='جديد', cta='شوف البوست الجديد في الصفحة')
    story(D+'ai_hands.jpg', P+'2026-12-17_story_2.jpg',
          [('شاركت فيديو',84,WHITE,False),('وطلع AI؟',104,INK,True),('ردّ على الستوري: إيه ولا لا',60,WHITE,False)],
          tag='سؤال', cta='الليلة: كيفاش تكشفو')
print('done', what)
