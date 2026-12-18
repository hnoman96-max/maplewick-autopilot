"""Custom 1280x720 thumbnail for L002 (run from repo root)."""
import os,sys; os.environ["ATLAS_LANDSCAPE"]="1"; os.environ["ATLAS_COVER_CLEAN"]="1"
sys.path[:0]=["engine_atlas","engine2d"]
import skia
from maps import W,H,draw_space,C,label,font,Cam
from scenes import render_spec, _cam
B="#4fb3ff"; Y="#ffd166"
BT=[(33.18,22.0),(34.08,22.0),(33.95,21.86),(33.72,21.72),(33.48,21.76),(33.30,21.88)]
spec={"cam":(32.9,21.95,48.0),"hl":{"EGY":("#e3b26a",255),"SDN":(B,200)},"labels":[(34.5,22.35,"EGYPT",0),(34.5,21.5,"SUDAN",0)]}
s=skia.Surface(W,H); c=s.getCanvas()
draw_space(c,0); render_spec(c,spec,5.0,5.0,0)
cam=_cam(spec,5.0,5.0)
pth=skia.Path()
for i,(lo,la) in enumerate(BT):
    (px,py),_=cam.point(lo,la); (pth.moveTo if i==0 else pth.lineTo)(px,py)
pth.close()
c.drawPath(pth,skia.Paint(AntiAlias=True,Color=C("#ffd400")))
c.drawPath(pth,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=6,Color=C("#1a1a1a")))
(x,y),_=cam.point(33.63,21.86)
c.drawCircle(x,y-15,175,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=12,Color=C("#ff3b3b")))
img=s.makeImageSnapshot()
o=skia.Surface(1280,720); oc=o.getCanvas()
oc.drawImageRect(img,skia.Rect(0,0,1280,720),skia.SamplingOptions(skia.FilterMode.kLinear))
sh=skia.GradientShader.MakeLinear([(0,0),(700,0)],[0xF0000000,0x00000000]); oc.drawRect(skia.Rect(0,0,700,720),skia.Paint(Shader=sh))
tf=skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Black.otf")
yy=250
for i,t in enumerate(["NO COUNTRY","WANTS THIS","LAND"]):
    f=skia.Font(tf,104)
    oc.drawString(t,48,yy,f,skia.Paint(AntiAlias=True,Color=0xFF000000,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeJoin=skia.Paint.kRound_Join))
    oc.drawString(t,48,yy,f,skia.Paint(AntiAlias=True,Color=C(Y) if i==2 else 0xFFFFFFFF)); yy+=112
o.makeImageSnapshot().save("output/atlas-L002-strangest-borders_thumb.png"); print("ok")
