import sys; sys.path.insert(0,''+REPO+'studio/engine')
REPO='/home/claude/weshbyte-media/'
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
from wbphoto import *
from wbstory import story
R=''+REPO+''
P=R+'media/2026-12-24/'; G_=R+'media/gen/'
def g(p): return G_+p+'.jpg'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
what = sys.argv[1:] or ['carousel','sidjil','news','band','story1','newsreel','gpt','story2']
if 'carousel' in what:
    T=6
    carousel_cover(g('2026-12-20/fl_sofa'), P+'2026-12-24_carousel_1.jpg', 'أقوى لقطات العام في TikTok', tag='TikTok', sub='اسحب باش تشوف', ai=True)
    carousel_point(g('2026-12-20/ea_stadium'), P+'2026-12-24_carousel_2.jpg', 1, 'كأس العالم 2026', 'الحدث رقم 1 في TikTok عبر العالم.', 2, T, ai=True)
    carousel_point(g('2026-12-23/gt_neon'), P+'2026-12-24_carousel_3.jpg', 2, 'GTA VI', 'أكثر لعبة في TikTok في 2026.', 3, T, ai=True)
    carousel_point(g('2026-12-19/cc_rooftop'), P+'2026-12-24_carousel_4.jpg', 3, 'Spider-Man: Brand New Day', 'الفيلم رقم 1 في القائمة.', 4, T, ai=True)
    carousel_point(g('2026-12-22/yt_headphones'), P+'2026-12-24_carousel_5.jpg', 4, 'أغنية العام', 'hate that i made you love me', 5, T, ai=True)
    carousel_cta(g('2026-12-22/ai_phone'), P+'2026-12-24_carousel_6.jpg', 'ترندات 2026', 'ابحث عليها في TikTok، وتابع واش بايت', ai=True)
if 'sidjil' in what:
    render([scene_image(g('2026-12-21/sj_hourglass'),[iw('31 ديسمبر؟ لا',88),ik('31 جانفي 2027',92)],'آخر أجل لتأكيد المستفيد الحقيقي',dur=2.4),
            scene_image(g('2026-12-21/sj_laptop'),[iw('خدمة جديدة',90),ik('عن بُعد',110)],'في بوابة سجل كوم',dur=2.4),
            scene_image(g('2026-12-21/sj_door'),[iw('بلا ما تروح',88),ik('للمصالح',110)],'للأشخاص المعنويين (الشركات)',dur=2.4),
            scene_image(g('2026-12-21/sj_window'),[iw('تأكد دركا',90),ik('ولا تستنى؟',100)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-24_reel_sidjilcom_jan31.mp4')
if 'news' in what:
    news_card(g('2026-12-22/oo_servers'), P+'2026-12-24_news_sovereign_ai.jpg', 'الذكاء الاصطناعي السيادي الجزائري يتفتح للمستعملين مطلع 2027', tag='ذكاء اصطناعي', source='سهم ميديا وأوراس', ai=True)
if 'band' in what:
    render([scene_image(g('2026-12-23/ft_cable'),[iw('سعة الإنترنت الدولية',72),ik('13,2 تيرابيت',96)],'بعدما كانت 1,5 بداية 2020',dur=2.4),
            scene_image(g('2026-12-23/ft_fibre'),[iw('يعني قريب',88),ik('9 مرات أكثر',100)],'حسب أوراس',dur=2.4),
            scene_image(g('2026-12-22/cr_fibre'),[iw('الهدف في 2027',86),ik('20,72 تيرابيت',90)],'حسب الوزير قدام البرلمان',dur=2.4),
            scene_image(g('2026-12-20/st_living'),[iw('حسيت بالفرق',88),ik('ولا لالا؟',110)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-24_reel_bandwidth.mp4')
if 'story1' in what:
    story(g('2026-12-19/ks_server'), P+'2026-12-24_story_1.jpg',
          [('الليلة على 19:00',80,WHITE,False),('الذكاء الاصطناعي الجزائري',66,INK,True),('وقتاش يتفتح؟',64,WHITE,False)],
          tag='جديد', cta='ما تفوتوش الريل')
if 'newsreel' in what:
    render([scene_image(g('2026-12-19/ks_server'),[iw('البنية التحتية جاهزة',78),ik('أكثر من 85%',96)],'للذكاء الاصطناعي السيادي',dur=2.4),
            scene_image(g('2026-12-20/wai_hall'),[iw('يتفتح للناس',88),ik('مطلع 2027',110)],'حسب وزير البريد والمواصلات',dur=2.4),
            scene_image(g('2026-12-21/an_hall'),[iw('الهدف',90),ik('تحكم وطني',104)],'في المعطيات والموارد التقنية',dur=2.4),
            scene_image(g('2026-12-22/oo_servers'),[ik('جزائري',110),iw('ولا ChatGPT؟',90)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-24_reel_sovereign_ai.mp4')
if 'gpt' in what:
    render([scene_image(g('2026-12-18/ef_phone'),[ik('ChatGPT',110),iw('يشوف الكاميرا تاعك',74)],'GPT-Live-1.2 من OpenAI',dur=2.4),
            scene_image(g('2026-12-22/ai_phone'),[iw('ومشاركة',90),ik('الشاشة',110)],'في iOS وفي Android',dur=2.4),
            scene_image(g('2026-12-17/ai_hands'),[iw('الفيديو',90),ik('للمدفوع',110)],'المجاني يدي نسخة Quip للصوت',dur=2.4),
            scene_image(g('2026-12-20/wai_city'),[iw('تخليه يشوف',88),ik('شاشتك؟',110)],'قولولنا في الكومنتير',dur=2.4),
            scene_outro(OUT,dur=2.4)], P+'2026-12-24_reel_gpt_live.mp4')
if 'story2' in what:
    story(g('2026-12-17/xi_night'), P+'2026-12-24_story_2.jpg',
          [('سؤال سريع',80,WHITE,False),('ذكاء اصطناعي جزائري',70,INK,True),('ولا ChatGPT؟',70,WHITE,False)],
          tag='سؤال', cta='ردّ بالجواب')
print('done', what)
