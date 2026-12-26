REPO='/home/claude/weshbyte-media/'
import sys; sys.path.insert(0,REPO+'studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
D=REPO+'media/gen/2026-12-27/'; P=REPO+'media/2026-12-27/'
import os; os.makedirs(P,exist_ok=True)
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
render([scene_image(D+'yt_wall.jpg',[iw('شحال تعرف',90),ik('من هاد القنوات؟',88)],'الأكثر مشاهدة في يوتيوب 2026',dur=2.0),
        scene_image(D+'yt_podium.jpg',[iw('الأولى',86),ik('MrBeast',110)],'حسب جدولو، قريب 45 مليار مشاهدة',dur=2.0),
        scene_image(D+'yt_wall.jpg',[iw('Jasmin and James',70),ik('T-Series',100)],'الثانية والثالثة',dur=2.0),
        scene_image(D+'yt_counter.jpg',[iw('Anaya Kandhal',74),ik('Cadel and Mia',84)],'الرابعة والخامسة',dur=2.0),
        scene_image(D+'yt_swipe.jpg',[iw('في الشورتس',90),ik('كل إعادة تتحسب',80)],'يوتيوب يحسبها مشاهدة من 2025',dur=2.0),
        scene_outro(OUT,dur=2.0)], P+'2026-12-27_reel_youtube_top_channels.mp4')
print('done')
