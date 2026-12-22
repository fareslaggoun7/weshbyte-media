import sys; sys.path.insert(0,'REPO/studio/engine')
from wbrender import INK, GREEN, WHITE
from wbreel2 import *
P='REPO/media/2026-12-22/'; D='REPO/media/gen/2026-12-22/'
G=GREEN; I=INK
def w(t,size=96,wt=800,col=I,box=None): return (t,size,wt,col,box)
def iw(t,size=96,wt=800): return (t,size,wt,WHITE,None)
def ik(t,size=110): return (t,size,800,INK,GREEN)
OUT=[w('تابع',72,400),w('واش بايت',110,800,I,G),w('لجديد',72,400),w('التقنية',100)]
render([scene_image(D+'cl_laptop.jpg',[ik('Sonnet 5.6',100),iw('بالمجاني',90)],'ولّى الموديل الافتراضي في Claude',dur=2.4),
        scene_image(D+'cl_laptop.jpg',[ik('Opus 5.6',100),iw('أدق في الكود',84)],'ويراجع خدمتو أكثر من 5.5',dur=2.4),
        scene_image(D+'cl_wire.jpg',[iw('جديد',86),ik('3D Builds',100)],'توصف الفكرة ويبنيلك موديل 3D',dur=2.4),
        scene_image(D+'cl_printer.jpg',[iw('السعر؟',90),ik('نفسو',100)],'نفس أسعار API تاع 5.5',dur=2.4),
        scene_outro(OUT,dur=2.4)], P+'2026-12-22_reel_claude_56.mp4')
