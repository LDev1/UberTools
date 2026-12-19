# Personaliza el proyecto Android recien generado: permisos de ubicacion e icono de radar.
from PIL import Image, ImageDraw
M='android/app/src/main/'
BG=(12,15,18,255); G=(47,191,113,255); O=(255,178,30,255)
def symbol(S, bg):
    k=4; W=S*k
    im=Image.new('RGBA',(W,W),BG if bg else (0,0,0,0)); d=ImageDraw.Draw(im)
    c=W/2; u=W/108
    def ring(r,w,col): d.ellipse([c-r*u,c-r*u,c+r*u,c+r*u],outline=col,width=int(w*u))
    ring(27,2.6,G); ring(18,2.6,(47,191,113,190)); ring(9,2.6,(47,191,113,130))
    d.line([c,c,c+19.5*u,c-19.5*u],fill=G,width=int(2.8*u))
    px,py=c+11*u,c-8*u; r=4.6*u
    d.ellipse([px-r,py-r,px+r,py+r],fill=O)
    return im.resize((S,S),Image.LANCZOS)
for n,f in {'mdpi':1,'hdpi':1.5,'xhdpi':2,'xxhdpi':3,'xxxhdpi':4}.items():
    P=M+f'res/mipmap-{n}/'
    symbol(int(108*f),False).save(P+'ic_launcher_foreground.png')
    L=int(48*f); T=int(108*f); m=int(T*18/108)
    sq=symbol(T,True).crop((m,m,T-m,T-m)).resize((L,L),Image.LANCZOS); sq.save(P+'ic_launcher.png')
    mask=Image.new('L',(L*4,L*4),0); ImageDraw.Draw(mask).ellipse([0,0,L*4-1,L*4-1],fill=255); mask=mask.resize((L,L),Image.LANCZOS)
    rd=Image.new('RGBA',(L,L),(0,0,0,0)); rd.paste(sq,(0,0),mask); rd.save(P+'ic_launcher_round.png')
open(M+'res/values/ic_launcher_background.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#0C0F12</color>\n</resources>\n')
s=open(M+'AndroidManifest.xml').read()
a='    <uses-permission android:name="android.permission.INTERNET" />'
assert a in s
s=s.replace(a,a+'\n    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />\n    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />\n    <uses-feature android:name="android.hardware.location.gps" android:required="false" />')
open(M+'AndroidManifest.xml','w').write(s)
print('Android listo')
