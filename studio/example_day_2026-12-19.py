import sys; sys.path.insert(0,'REPO/studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
P='/mnt/project-files/weshbyte/posts/2026-12-19/'; D='REPO/media/gen/2026-12-19/'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what = sys.argv[1:] or ['news','carousel','arpce','capcut','kasp','stories']
if 'news' in what:
    news_card(D+'doc_wait.jpg', P+'2026-12-19_news_documents.jpg', 'وثائق البوابة الرقمية موقّعة إلكترونيًا: ما كانش مبرر لرفضها', tag='رقمنة', source='TSA', ai=True)
if 'carousel' in what:
    carousel_cover(D+'cash_keys2.jpg', P+'2026-12-19_carousel_1.jpg', 'واش ما بقاش يتخلّص بالكاش؟', tag='قانون جديد', sub='مرسوم تنفيذي 26-396', ai=True)
    carousel_point(D+'cash_algiers.jpg', P+'2026-12-19_carousel_2.jpg', 1, 'بلا كاش مهما كان المبلغ', 'العقار، السيارات والعتاد عند الوكلاء والموزعين، اليخوت وقوارب النزهة، والتأمينات الإجبارية.', 2, 5, ai=True)
    carousel_point(D+'cash_gold.jpg', P+'2026-12-19_carousel_3.jpg', 2, 'من مليون دج وفوق', 'الذهب والأحجار الكريمة عند التجار، التحف والأعمال الفنية، والبيع في المزاد العلني.', 3, 5, ai=True)
    carousel_point(D+'cash_terminal.jpg', P+'2026-12-19_carousel_4.jpg', 3, 'كيفاش تخلّص؟', 'بالشيك، التحويل، البطاقة، الاقتطاع ولا وسيلة دفع أخرى عبر البنك. تاريخ التطبيق ما جاش في الخبر.', 4, 5, ai=True)
    carousel_cta(D+'cash_gavel.jpg', P+'2026-12-19_carousel_5.jpg', 'احفظ البوست', 'وبعثو للي راهو يحوّس على طونوبيل', ai=True)
if 'arpce' in what:
    render([scene_image(D+'arp_highway.jpg',[ik('411',130),iw('مليون دج',90),iw('غرامات',80)],'على موبيليس، أوريدو وجيزي',dur=3.2),
            scene_image(D+'arp_folders2.jpg',[iw('حسب',70,400),ik('ARPCE',110),iw('بعد 4 حملات',80),iw('مراقبة',80)],'بيان سلطة الضبط يوم 17 ديسمبر',dur=3.4),
            scene_image(D+'arp_desert.jpg',[ik('موبيليس 249',100),iw('أوريدو 110',90),iw('جيزي 52',90)],'بالمليون دج، تقريبًا',dur=4.0),
            scene_image(D+'arp_dash.jpg',[iw('التغطية',90),iw('في',70,400),ik('الطريق',110)],'كيما الطريق السيار شرق غرب',dur=3.6),
            scene_image(D+'arp_folders2.jpg',[iw('و',70,400),ik('هوية المشتركين',90)],'نقائص في التعرّف على هوية المشتركين',dur=3.2),
            scene_stripe_title([w('الريزو',90),w('في الطريق',90),w('عندك كيفاش؟',100,800,I,G)],'قولولنا في الكومنتير',dur=3.0),
            scene_outro(OUT)], P+'2026-12-19_reel_arpce.mp4')
if 'capcut' in what:
    render([scene_image(D+'cc_cafe2.jpg',[iw('حتى',70,400),ik('CapCut',120),iw('صيني',90)],'الشعب الصيني ماله حل',dur=3.0),
            scene_image(D+'cc_laptop.jpg',[iw('حيلة',80),ik('Auto Captions',96)],'الترجمة التلقائية تربحلك الوقت',dur=3.2),
            scene_image(D+'cc_rooftop.jpg',[ik('1',120),iw('مشروع جديد',90)],'حط الفيديو في مشروع جديد',dur=2.8),
            scene_image(D+'cc_cafe2.jpg',[ik('2',120),iw('Captions',90)],'اضغط Captions تحت',dur=2.8),
            scene_image(D+'cc_laptop.jpg',[ik('3',120),iw('Auto Captions',80),iw('Generate',80)],'أكّد اللغة واضغط Generate',dur=3.2),
            scene_image(D+'cc_rooftop.jpg',[ik('4',120),iw('صلّح الكلمات',90)],'والتوقيت من بعد',dur=2.8),
            scene_stripe_title([w('جرّب',90),w('العربية',100,800,I,G),w('وقولنا',90)],'تفهم الدارجة ولا لا؟',dur=3.0),
            scene_outro(OUT)], P+'2026-12-19_reel_capcut.mp4')
if 'kasp' in what:
    render([scene_image(D+'ks_server.jpg',[iw('الهاكرز',90),iw('في',70,400),ik('2027',120)],'ما يخدموش وحدهم',dur=3.2),
            scene_image(D+'ks_laptop2.jpg',[ik('وكلاء AI',100),iw('يديرو الهجوم',90)],'الإنسان يحدد الهدف والـ AI يدير الباقي',dur=3.6),
            scene_image(D+'ks_padlock.jpg',[iw('نماذج',90),ik('مفتوحة',110)],'تخدم على أجهزة عادية بلا حماية المزوّد',dur=3.4),
            scene_image(D+'ks_laptop2.jpg',[iw('كود',90),iw('بالـ AI',90),ik('بلا مراجعة',100)],'يدخل للشركات ويفتح ثغرات',dur=3.4),
            scene_image(D+'ks_server.jpg',[iw('تقارير',90),ik('مزيّفة',110)],'تغرّق برامج Bug Bounty',dur=3.2),
            scene_stripe_title([w('تراجع',90),w('الكود',90),w('اللي يكتبهولك AI؟',90,800,I,G)],'حسب توقعات Kaspersky',dur=3.2),
            scene_outro(OUT)], P+'2026-12-19_reel_kaspersky.mp4')
if 'stories' in what:
    story(D+'arp_highway.jpg', P+'2026-12-19_story_1.jpg',
          [('411 مليون دج',96,WHITE,False),('غرامات على المتعاملين',80,INK,True),('شكون خلّص أكثر؟',64,WHITE,False)],
          tag='جديد', cta='الجواب في الريل الجاي')
    story(D+'arp_dash.jpg', P+'2026-12-19_story_2.jpg',
          [('الريزو في الطريق عندك',72,WHITE,False),('مليح ولا يقطع؟',96,INK,True),('ردّ: مليح / يقطع / والو',58,WHITE,False)],
          tag='سؤال', cta='الريل في الصفحة')
print('done', what)
