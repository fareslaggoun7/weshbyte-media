import sys; sys.path.insert(0,'studio/engine')
from wbrender import *
from wbreel2 import *
G=GREEN; I=INK; Wt=WHITE
D='media/2026-12-15/gemini/'
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
sc=[scene_image(D+'medusa_seabed_cable.jpg',[w('كابل',110,800,Wt),w('بحري',110,800,I,G),w('جديد',90,800,Wt),w('يربط',70,400,Wt),w('الجزائر',100,800,Wt),w('بأوروبا',90,800,Wt)],'واش يتبدل في الإنترنت؟',dur=3.4),
    scene_circle_point(1,[w('يوصل',70,400),w('للعاصمة',100),w('و',70,400),w('القل',110,800,I,G)]),
    scene_image_card(D+'medusa_map.jpg',[w('أكثر من',70,400),w('8700 كلم',110,800,I,G),w('في المتوسط',80),w('ويربط أكثر من 10 دول',64,400)],dur=3.4),
    scene_image(D+'medusa_fibre_section.jpg',[w('حتى',70,400,Wt),w('20 تيرابيت',110,800,I,G),w('في الثانية',80,800,Wt),w('لكل زوج ألياف',60,400,Wt)],dur=3.2),
    scene_circle_point(2,[w('يدخل الخدمة',80),w('في منتصف',70,400),w('2027',120,800,I,G)]),
    scene_outro([w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('الجزائر',100)])]
out='/tmp/2026-12-15_reel_medusa_v2.mp4'
render(sc,out); print(out)
