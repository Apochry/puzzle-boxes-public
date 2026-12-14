# Paints the autumn orchard backdrop (room.png) for Ember. Run with Python 3, numpy and Pillow in this folder.
import numpy as np
from PIL import Image, ImageFilter
W,H=1672,941
rng=np.random.default_rng(1871)
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
u=X/W; v=Y/H
def lerp(a,b,t):return a+(b-a)*t[...,None]
def col(h):h=h.lstrip('#');return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)],np.float32)
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
# sky: indigo dusk to rose to amber at the horizon, sun low right of centre
sun=(.64,.5)
img=lerp(col('#1a1230'),col('#5c2f4e'),ss(0,.32,v))
img=lerp(img,col('#c0604a'),ss(.25,.45,v))
img=lerp(img,col('#f3a54e'),ss(.4,.53,v))
d=np.hypot((u-sun[0])*1.78,v-sun[1])
img+=col('#ffb455')[None,None]*(np.exp(-d*5.5)*.55)[...,None]
img+=col('#fff0c0')[None,None]*(np.exp(-d*28)*.9)[...,None]
# soft cloud bands
for k in range(9):
 cy=rng.uniform(.12,.42);cx=rng.uniform(-.1,1.1);w=rng.uniform(.2,.5);h=rng.uniform(.012,.03)
 band=np.exp(-((u-cx)/w)**2-((v-cy)/h)**2)
 tone=lerp(col('#6a3550')[None,None].repeat(1,0),col('#f6a36a')[None,None],np.array([[ss(.1,.45,np.array(cy))]]).astype(np.float32))[0,0]
 img=img*(1-band[...,None]*.55)+tone*band[...,None]*.55
# stars in the upper sky
for k in range(260):
 x,y=rng.uniform(0,W),rng.uniform(0,H*.25)
 b=rng.uniform(.2,1)*(1-y/(H*.25))
 r=2
 xi,yi=int(x),int(y)
 img[max(0,yi-r):yi+r+1,max(0,xi-r):xi+r+1]+=np.float32(b*.15)
 img[yi,xi]+=np.float32(b*.6)
def stamp(img,x,y,r,c,a=1,soft=.5):
 x0,x1=int(max(0,x-r*1.6)),int(min(W,x+r*1.6+1));y0,y1=int(max(0,y-r*1.6)),int(min(H,y+r*1.6+1))
 if x0>=x1 or y0>=y1:return
 yy,xx=np.mgrid[y0:y1,x0:x1]
 dd=np.hypot(xx-x,yy-y)/r
 m=(1-ss(1-soft,1,dd))*a
 img[y0:y1,x0:x1]=img[y0:y1,x0:x1]*(1-m[...,None])+np.asarray(c,np.float32)*m[...,None]
def ridge(base,amp,seed,octs=5):
 r=np.random.default_rng(seed);xs=np.arange(W)/W;h=np.zeros(W)
 for o in range(octs):
  f=2**o*1.5;h+=amp/(1.7**o)*np.sin(xs*f*6.283+r.uniform(0,6.3))
 return base+h
# distant hills with hazy autumn woods, three layers, warmer and darker nearer
haze=col('#e49a68')
layers=[(.52,.035,'#a66a6a',.55,5),(.58,.03,'#7a4446',.35,7),(.64,.04,'#4c2630',.15,9)]
for base,amp,tone,hz,seed in layers:
 top=ridge(base,amp,seed)*H
 c=col(tone)*(1-hz)+haze*hz
 mask=(Y>=top[None,:])
 img[mask]=np.broadcast_to(c,img.shape)[mask]
 # canopy bumps along the ridge
 for k in range(int(W/1.2)):
  x=rng.uniform(0,W);yb=top[int(x)%W]+rng.uniform(0,25)
  r=rng.uniform(3,8)*(1+seed/12)
  tint=col(rng.choice(['#d2552c','#e58a2c','#c43d2a','#e8b84a','#8a3a2c']))
  cc=(tint*.3+c*.7)*(1-hz*.4)+haze*hz*.4
  stamp(img,x,yb+r*.3,r,cc*rng.uniform(.85,1.1),1,.25)
# a still lake catching the sky
lake=.71
ripple=(np.sin(Y*.35+np.sin(X*.011)*4)*.5+.5)*.6+.4
refl=np.flipud(img[int(2*lake*H-H):int(lake*H)][::-1][::-1]) if False else None
mirror=img[np.clip((2*lake*H-Y+np.sin(Y*.3+X*.004)*2).astype(int),0,H-1),X.astype(int)]
lakem=(Y>lake*H)
img[lakem]=(mirror*.55+col('#2a1a26')*.45)[lakem]
img[lakem]+=(col('#ffc070')*np.exp(-((u-sun[0])*9)**2)*ripple*.25)[lakem][:,None] if False else 0
gl=(np.exp(-((u-sun[0])*12)**2)*ripple*.22*lakem)[...,None]
img+=col('#ffc070')*gl
# near orchard: rows of round autumn trees across the water's far shore
def tree(x,yb,s,dark=0.):
 trunk=col('#2a160f')
 for t in np.linspace(0,1,12):stamp(img,x+np.sin(t*3)*s*.05,yb-t*s*.9,s*.07*(1-t*.4),trunk,1,.3)
 palette=['#c8401e','#e2702a','#f0a83a','#b02a1c','#e9c24a','#9c3a20']
 base=col(rng.choice(palette))
 for k in range(int(30+s)):
  a=rng.uniform(0,6.283);rr=np.sqrt(rng.uniform(0,1))*s*.62
  cx,cy=x+np.cos(a)*rr*1.1,yb-s*1.05+np.sin(a)*rr*.85
  light=np.clip(.55+.6*((cx-x)*(sun[0]*W-x)>0)*.5-.45*(cy-(yb-s*1.05))/s,0.25,1.25)
  c=np.clip(base*light*rng.uniform(.8,1.15),0,1)*(1-dark)+col('#1a0c10')*dark
  stamp(img,cx,cy,s*rng.uniform(.12,.22),c,.9,.5)
for k in range(46):
 x=rng.uniform(0,W);s=rng.uniform(26,40)
 tree(x,lake*H+2+rng.uniform(-3,3),s,.35)
for k in range(22):
 x=rng.choice([rng.uniform(0,W*.3),rng.uniform(W*.7,W)]);s=rng.uniform(55,85)
 tree(x,H*rng.uniform(.8,.86),s,.25)
# foreground: dark maple trunks framing both sides with leaves overhead
def trunk(x0,lean,w):
 for t in np.linspace(0,1,120):
  y=H*(1.05-t*1.1);x=x0+lean*t*t*W*.08
  stamp(img,x,y,w*(1-t*.35),col('#140a08')*(1+.4*np.sin(t*40)*.1),1,.2)
 return x0+lean*W*.08
trunk(W*.035,1,46);trunk(W*.97,-1,52);trunk(W*.12,.6,20);trunk(W*.885,-.5,24)
# branches
for side in [-1,1]:
 for k in range(9):
  x0=W*(.5-side*rng.uniform(.43,.47));y0=H*rng.uniform(.02,.45)
  ang=rng.uniform(-.7,.1);L=rng.uniform(160,380);bend=rng.uniform(-.5,.5)
  px,py=x0,y0
  for t_ in np.linspace(0,1,90):
   a=ang+bend*t_
   px+=side*np.cos(a)*L/90;py+=np.sin(a)*L/90
   stamp(img,px,py,max(1.5,14*(1-t_)**1.3),col('#140906'),1,.25)
# leaf canopy across the top corners, in clumps
clumps=[]
for side in [-1,1]:
 for k in range(26):
  clumps.append((W*(.5-side*(.5-abs(rng.normal(0,.15)))),abs(rng.normal(0,.2))*H,rng.uniform(30,70)))
for cx,cy,cr in clumps:
 if abs(cx-W*.5)<W*.3:continue
 base=col(rng.choice(['#b9321a','#d8642a','#e9a33a','#9c2416','#c85a22']))
 for k in range(int(cr*2.2)):
  a=rng.uniform(0,6.283);rr=np.sqrt(rng.uniform())*cr
  x,y=cx+np.cos(a)*rr,cy+np.sin(a)*rr*.75
  shade=np.clip((y-cy)/cr*.5+.5,0,1)*.6+.15*(1-y/H)
  c=base*rng.uniform(.8,1.2)
  c=c*(1-shade)+col('#1a0a08')*shade
  stamp(img,x,y,rng.uniform(4,9),np.clip(c,0,1),.95,.3)
# falling leaves in the air
for k in range(40):
 x,y=rng.uniform(0,W),rng.uniform(0,H*.8);r=rng.uniform(2.5,5)
 stamp(img,x,y,r,col(rng.choice(['#e0702a','#f0b040','#c03a1c'])),.9,.3)
# hanging lantern on the left (matches the shader glow at 0.046,0.329)
lx,ly=W*.046,H*.329
for t in np.linspace(0,1,40):stamp(img,lx,ly-30-t*90,2,col('#120806'),1,.1)
stamp(img,lx,ly,70,col('#ffa040'),.35,1)
stamp(img,lx,ly,34,col('#ffc060'),.55,1)
stamp(img,lx,ly,15,col('#fff0c0'),1,.6)
img[int(ly-22):int(ly-18),int(lx-14):int(lx+14)]=col('#2a1608')
img[int(ly+16):int(ly+20),int(lx-12):int(lx+12)]=col('#2a1608')
# vignette and grain
vig=1-.55*ss(.35,.95,np.hypot((u-.5)*1.1,(v-.45)*1.3))
img*=vig[...,None]
img+=rng.normal(0,.012,img.shape).astype(np.float32)
im=Image.fromarray((np.clip(img,0,1)**1.0*255).astype(np.uint8))
im=im.filter(ImageFilter.GaussianBlur(1.1))
im.save('room.png',optimize=True)
