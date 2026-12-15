import sys, os; sys.path.insert(0,'studio/engine')
from wbrender import *
from wbreel2 import *
out='out'; G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
# 1) Reel: OpenAI Skydive
sc=[scene_stripe_title([w('ChatGPT',110,800,I,G),w('ولا',70,400),w('يخدم',120),w('على الماك',80,700),w('تاعك',70,400)],'بالصوت، وبلا ما تلمس الفأرة'),
    scene_circle_point(1,[w('تهدر',110,800,I,G),w('ولا',70,400),w('تكتب',100),w('وهو يكليكي ويكتب',64,700)]),
    scene_circle_point(2,[w('مهمة',70,400),w('11 دقيقة',100),w('ولات',70,400),w('دقيقتين',110,800,I,G)]),
    scene_circle_point(3,[w('تحرك',70,400),w('الفأرة',100),w('ترجعلك',70,400),w('القيادة',110,800,I,G)]),
    scene_circle_point(4,[w('macOS',100,800,I,G),w('برك',70,400),w('حاليًا',70,400),w('و',70,400),w('Windows',90),w('قريب',90)]),
    scene_outro([w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)])]
render(sc,f'{out}/2026-12-15_reel_skydive.mp4')
# 2) Carousel: Gemini agent
s=[cover_slide('ذكاء اصطناعي','Google طلقت Agent جديد في Gemini يخدم في بلاصتك','مجاني، وبدا يوصل من 14 ديسمبر'),
   tip_slide(1,'ملخص كل صباح','إيميلات مهمة، مهام، ويحذرك كي يكون عندك موعدين في نفس الوقت.',[],'2/5'),
   tip_slide(2,'يعيّط ويشري في بلاصتك','يعيّط للمحلات ويطلب الأسعار، كيما قراجات الميكانيك، ويشري أونلاين بالكارت المحفوظة في Google Pay.',[],'3/5'),
   tip_slide(3,'وقبل كل خطوة مهمة يسقسيك','قبل ما يشري ولا يبعث رسالة، يستنى موافقتك بكلمة ولا بلمسة.',['حاليًا: أمريكا، كندا، أستراليا وكوريا الجنوبية','Gemini Live أسرع بأكثر من 3 مرات، ومتوفر في كل العالم'],'4/5'),
   cta_slide('WeshByte | واش بايت','تخلي AI يشري بالكارت تاعك؟','قولنا في الكومنتير، واحفظ البوست','5/5')]
for i,im in enumerate(s,1): im.convert('RGB').save(f'{out}/2026-12-15_carousel_gemini_{i}.jpg',quality=92)
# 3) News card: Xbox / GTA VI
im = Image.new('RGBA', (1080, 1350), INK); d = ImageDraw.Draw(im)
y = pill(d, 1080-96, 110, 'ألعاب', font(800, 34), GREEN, INK)
y = draw_rtl(d, 1080-96, y+90, 'إكس بوكس تعترف: وقّفنا حسابات بالغلط بسبب GTA VI', font(800, 108), WHITE, 1080-192, 1.3)
d.rectangle((1080-96-160, y+40, 1080-96, y+52), fill=GREEN)
draw_rtl(d, 1080-96, y+100, 'إنجاز في اسمو كلمة نابية تشارك وحدو، تبلّغ عليه، وتوقفت حسابات يومين. Microsoft صلّحت المشكل.', font(400, 46), (200,204,196), 1080-192, 1.55)
brand_footer(im, d, True)
im.convert('RGB').save(f'{out}/2026-12-15_card_xbox.jpg', quality=92)
print('ok')
