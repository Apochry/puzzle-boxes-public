# EMBER | Blender procedural lantern workshop
import bpy, math, random, os, json, struct, zlib, numpy as np
from math import sin,cos,pi,sqrt,atan2
from mathutils import Vector,Matrix,Euler
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bpy.ops.wm.read_factory_settings(use_empty=True)
random.seed(1871)
T=pi*2
G='gold'; B='brass'; D='bronze'; K='iron'; W='wood'; E='enamel'; N='navy'; I='ivory'; C='copper'; A='aqua'; R='ruby'; L='ink'; S='silver'
palette={G:('ecc07a',.88,.28),B:('bd863d',.84,.34),D:('80502c',.78,.37),K:('343134',.79,.38),W:('53291c',.12,.37),E:('105057',.34,.24),N:('132733',.45,.32),I:('e5cc9c',.14,.41),C:('ba5833',.8,.3),A:('37e8ed',.36,.18),R:('a62918',.5,.19),L:('100f10',.23,.55),S:('c5ced2',.85,.27),'velvet':('51101c',0,.89),'lamp':('ffe999',.08,.22),'leather':('1e2421',.08,.68),'stone':('505055',.28,.67),'milk':('a8f5e2',.15,.19),'coral':('ff6149',.04,.22),'jade':('256750',.45,.31),'wine':('7e3335',.54,.34),'ocean':('214b7a',.43,.27),'plum':('5b3967',.39,.35),'honey':('a56c25',.6,.37)}
palette.update({E:('0b5347',.37,.21),N:('0b2526',.43,.265),I:('f4dfb7',.18,.26),R:('ab1732',.42,.18),W:('46211d',.14,.33),G:('f2c47c',.89,.239),B:('af7237',.85,.3),S:('c2ced7',.8,.24),'leather':('152b24',.07,.59),'pearl':('cffce8',.31,.177),'pool':('279c95',.41,.21),'olive':('849032',.53,.23),'iris':('7e499e',.43,.21),'carmine':('de4455',.48,.21),'azure':('306aa2',.41,.225),'fern':('448765',.52,.26),'night':('0c1014',.24,.25),'garnet':('601325',.42,.23),'opal':('92e8bc',.25,.19),'amber':('ffc35e',.41,.145),'biscuit':('cd9150',.2,.37)})
palette.update({
 W:('451913',.05,.34),N:('0e1b35',.38,.234),K:('242133',.71,.34),E:('095164',.38,.233),
 B:('be7634',.86,.337),G:('eabd6e',.88,.244),D:('70412e',.77,.365),S:('cdc8b8',.84,.22),
 'azure':('174c89',.31,.228),'ocean':('102e5c',.46,.233),'shell':('eeebd2',.27,.26),'whale':('112f51',.42,.209),
 'nacre':('a5d9cf',.37,.192),'swell':('238398',.43,.216),'spray':('bae0df',.42,.221),
 'tsuki':('ffe6ac',.37,.26),'red':('b52419',.36,.227),'sanguine':('701417',.36,.24),
 'foil':('cb9143',.64,.374),'strand':('e1b35a',.63,.26),'bone':('d1c497',.29,.3),
 'blued':('152b38',.76,.286),'glass':('05b5c9',.33,.175),'dusk':('312141',.4,.254),
 'leather':('101922',.07,.454),'black':('090f18',.46,.217),'silk':('581e2f',.05,.68),
 'silver':('afbfc8',.85,.255),'mica':('96b3dc',.45,.192),'peach':('ed8962',.28,.26),
 'sea':('0c5771',.42,.24),'deep':('0c1c35',.31,.214),'weed':('155043',.22,.39),
 'fire':('ffbb64',.12,.21),'celadon':('609881',.36,.24),'indigo':('26375e',.34,.245)
})
palette.update({N:('102b32',.48,.25),E:('13584d',.39,.231),W:('43131a',.12,.28),R:('90172a',.43,.203),I:('f1dbb2',.12,.27),'garnet':('500e1d',.36,.264),'leather':('221c2a',.08,.52),'fir':('093735',.27,.37),'snow':('e3f1e3',.21,.34),'rose':('ee5963',.21,.26),'rhodium':('748f9f',.83,.31),'ice':('4dbbdb',.37,.19),'plasma':('6ccff4',.09,.25)})
# Autumn lacquer, walnut and copper for the lamplighter's cabinet
palette.update({W:('3e1a10',.06,.34),N:('2b1328',.42,.25),E:('1c4436',.38,.23),R:('a32a14',.42,.2),I:('f2dcb0',.12,.28),
 C:('c2603a',.86,.29),D:('6e3b22',.78,.36),B:('b87633',.86,.32),G:('ecbc6c',.88,.24),K:('2a2224',.72,.36),
 'leather':('2a1712',.08,.55),'velvet':('3a0d12',0,.85),'garnet':('5a1019',.4,.25),
 'ochre':('c98a2e',.42,.27),'rust':('8a3414',.5,.29),'loam':('2c1a10',.04,.82),'wheat':('f3c766',.9,.2),
 'stalk':('7a5a2a',.55,.4),'flame':('ffb04a',.05,.3),'pumpkin':('d9611a',.22,.33),'moss':('4a5e24',.3,.42),
 'plum':('48203f',.4,.27),'paper':('e8d2a4',.03,.62),'tine':('d9dde0',.9,.18),'crystal':('f6e7c8',.1,.05),
 'maple':('c0361a',.35,.24),'birch':('e0a93a',.4,.25),'oak':('8f5a1c',.45,.3),'soot':('120c0b',.1,.7),
 'amber':('ffb34a',.41,.15),'lamp':('ffd48a',.08,.22)})
mats={}
for name,(col,metal,rough) in palette.items():
 m=mats[name]=bpy.data.materials.new(name)
 m.diffuse_color=[(n/255)**2.2 for n in bytes.fromhex(col)]+[1]
 m.metallic=metal;m.roughness=rough
parts={}; buf=defaultdict(lambda:[[],[]]); meta=[]
def group(name,parent=None,p=(0,0,0),rot=(0,0,0)):
 global part
 part=name
 ob=bpy.data.objects.new(name,None);bpy.context.collection.objects.link(ob)
 ob.empty_display_size=.08
 if parent:ob.parent=parts[parent]
 ob.location=p;ob.rotation_mode='XYZ';ob.rotation_euler=rot
 parts[name]=ob
 meta.append([name,parent,p,rot])
def at(name):
 global part
 part=name
def geom(m,v,f):
 V,F=buf[(part,m)]
 k=len(V);V.extend(v);F.extend([tuple(k+x for x in a) for a in f])
def polar(r,i,n=12):
 a=i*T/n;return r*sin(a),r*cos(a)
def join(m,rings,closed=False,caps=True):
 n=len(rings[0]);l=len(rings);faces=[]
 for i in range(l if closed else l-1):
  j=(i+1)%l
  for x in range(n):
   y=(x+1)%n;faces.append((i*n+x,i*n+y,j*n+y,j*n+x))
 if not closed and caps:faces.extend([tuple(reversed(range(n))),tuple(range((l-1)*n,l*n))])
 geom(m,[p for row in rings for p in row],faces)
def lathe(m,x,y,profile,n=64,closed=False):
 circle=[(cos(T*i/n),sin(T*i/n)) for i in range(n)]
 join(m,[[(x+u*r,y+v*r,z) for u,v in circle] for r,z in profile],closed)
def cyl(m,x,y,z,r,h,b=.008,n=48):
 b=min(b,h*.4,r*.42)
 lathe(m,x,y,[(r-b,z),(r,z+b),(r,z+h-b),(r-b,z+h)] if b else [(r,z),(r,z+h)],n)
def ring(m,x,y,z,r,w,h,b=.006,n=96):
 b=min(w*.4,h*.43,b)
 lathe(m,x,y,[(r,z),(r,z+h-b),(r-b,z+h),(r-w+b,z+h),(r-w,z+h-b),(r-w,z)],n,True)
def wire(m,x,y,z,r,t,n=84,s=6):
 lathe(m,x,y,[(r+t*cos(T*i/s),z+t*sin(T*i/s)) for i in range(s)],n,True)
def pearl(m,x,y,z,r,h=None,n=12):
 lathe(m,x,y,[(r*cos(i*pi/q),z+(h or r)*sin(i*pi/q)) for q in [24 if r>=.1 else 14 if r>=.035 else 8] for i in range(1-q//2,q//2)],n)
def shape(m,pts,z,h,b=0):
 if sum(a*d-c*bb for (a,bb),(c,d) in zip(pts,pts[1:]+pts[:1]))<0:pts=pts[::-1]
 b=min(b,h*.44)
 def shrink(i):
  p=Vector(pts[i]);d=(p-Vector(pts[i-1])).normalized();e=(Vector(pts[(i+1)%len(pts)])-p).normalized()
  v=(d+e)/max(.3,1+d.dot(e));return (p.x-b*v.y,p.y+b*v.x)
 ss=[shrink(i) for i in range(len(pts))] if b else pts
 join(m,[[(x,y,z) for x,y in pts],[(x,y,z+h-b) for x,y in pts],[(x,y,z+h) for x,y in ss]] if b else [[(x,y,z) for x,y in pts],[(x,y,z+h) for x,y in pts]])
def box(m,x,y,z,w,d,h,b=.009,c=0,a=0):
 u=w/2;v=d/2;c=min(c,u*.99,v*.99)
 coords=[(-u,-v),(u,-v),(u,v),(-u,v)] if c==0 else [(-u+c,-v),(u-c,-v),(u,-v+c),(u,v-c),(u-c,v),(-u+c,v),(-u,v-c),(-u,-v+c)]
 shape(m,[(x+i*cos(a)-j*sin(a),y+i*sin(a)+j*cos(a)) for i,j in coords],z,h,min(b,u*.7,v*.7))
def line(m,pts,t,n=5):
 ps=[Vector(p) for p in pts];loops=[]
 # Keep a continuous tangent at the join instead of doubling the first span.
 if len(ps)>3 and (ps[-2]-ps[0]).length<.00001 and (ps[-1]-ps[1]).length<.00001:ps.pop()
 loop=len(ps)>3 and (ps[-1]-ps[0]).length<.00001
 if loop:ps.pop()
 ax=Vector((0,0,1))
 for i,p in enumerate(ps):
  d=(ps[(i+1)%len(ps)]-ps[i-1] if loop else ps[min(i+1,len(ps)-1)]-ps[max(0,i-1)]).normalized()
  if abs(d.dot(ax))>.98:ax=Vector((1,0,0)) if abs(d.x)<.9 else Vector((0,1,0))
  a=ax.cross(d).normalized()
  ax=d.cross(a).normalized()
  loops.append([tuple(p+(cos(T*k/n)*a+sin(T*k/n)*ax)*t) for k in range(n)])
 join(m,loops,loop)
def frame(m,x,y,z,w,d,t,c=.08):
 u=w/2;v=d/2
 line(m,[(x+i,y+j,z) for i,j in [(-u,-v+c),(-u+c,-v),(u-c,-v),(u,-v+c),(u,v-c),(u-c,v),(-u+c,v),(-u,v-c),(-u,-v+c),(-u+c,-v)]],t,6)
def screw(x,y,z,r=.046):
 # Recessed steel seat, turned rim and two chamfered cheeks divided by a real slot.
 a=random.random()*pi
 cyl(D,x,y,z-.003,r*1.18,.015,.004,32)
 lathe(G,x,y,[(r,z+.009),(r,z+.016),(.966*r,z+.018)],32)
 cyl(L,x,y,z+.017,.963*r,.002,.0004,32)
 for sign in [0,pi]:
  def half(rad,cut,h):
   b=math.asin(cut/rad)
   return [(x+r*rad*cos(t),y+r*rad*sin(t),z+h) for i in range(17) for t in [a+sign+b+(pi-2*b)*i/16]]
  join(G,[half(.969,.094,.0177),half(.955,.094,.022),half(.843,.096,.028),half(.772,.146,.03)])
def ticks(m,x,y,z,r,n,w,d,h,k=1):
 for i in range(n):
  l=d*(1 if i%k==0 else .48)
  u,v=polar(r-l*.5,i,n)
  box(m,x+u,y+v,z,w*(1 if i%k==0 else .78),l,h,0,0,-T*i/n)
def star(m,x,y,z,r,h=.016,n=4,a=0,f=.31):
 shape(m,[(x+u,y+v) for i in range(2*n) for u,v in [polar(r*(f if i%2 else 1),i+a,n*2)]],z,h)
def gems(m,x,y,z,r,count,t):
 for i in range(count):
  u,v=polar(r,i,count);pearl(m,x+u,y+v,z,t,t*.82,8)
def medallion(x,y,z,r,mat=E):
 cyl(D,x,y,z,r,.065,.018);ring(G,x,y,z+.05,r*.97,.032,.04);cyl(mat,x,y,z+.048,r*.97-.034,.029)
def curve(p0,p1,p2,p3,n=16):
 out=[]
 for i in range(n+1):
  t=i/n;u=1-t
  out.append(tuple(a*u*u*u+3*b*t*u*u+3*c*t*t*u+d*t*t*t for a,b,c,d in zip(p0,p1,p2,p3)))
 return out
def ribbon(m,path,z,w,h,carved=False,steps=10):
 # Rounded and tapered cross-section swept normal to a Bezier centreline.
 rows=[]
 for i,(x,y) in enumerate(path):
  t=i/(len(path)-1)
  a,b=path[max(0,i-1)];c,d=path[min(len(path)-1,i+1)]
  le=math.hypot(c-a,d-b)
  dx,dy=(b-d)/le,(c-a)/le
  wd=w(t) if callable(w) else w
  ht=h(t) if callable(h) else h
  zz=z(t) if callable(z) else z
  if carved:
   profile=[(1,0),(.76,.32),(.42,.52),(.14,.84),(0,1),(-.14,.84),(-.42,.52),(-.76,.32),(-1,0),(-.68,-.15),(0,-.26),(.68,-.15)]
  else:profile=[(cos(j*T/steps),sin(j*T/steps)) for j in range(steps)]
  rows.append([(x+dx*wd*a,y+dy*wd*a,zz+ht*b) for a,b in profile])
 join(m,rows)
def leaf(path,z,w,h,m=G):
 def bulk(t):return .024+sin(pi*t)**.8*(1.2-.48*t)
 ribbon(m,path,z,lambda t:w*bulk(t),lambda t:h*bulk(t),True)
def gear(x,y,z,r,teeth,m=B):
 # Continuous milled root, tapered tooth shoulders, polished top chamfer
 def contour(shrink,ht):
  profile=[(-.50,.928),(-.362,.928),(-.286,.955),(-.187,1.059),(-.13,1.073),(.13,1.073),(.187,1.059),(.286,.955),(.362,.928)]
  return [(x+cos(a)*(d*r-shrink),y+sin(a)*(d*r-shrink),z+ht) for i in range(teeth) for k,d in profile for a in [(i+k)*T/teeth]]
 def inner(d,h):
  return [(x+d*r*cos((i-4.5)*T/(9*teeth)),y+d*r*sin((i-4.5)*T/(9*teeth)),z+h) for i in range(9*teeth)]
 join(m,[contour(.005,0),contour(0,.006),contour(0,.043),contour(.005,.05),inner(.81,.05),inner(.775,.042),inner(.775,0)],True)
 wire(D,x,y,z+.051,r*.87,r*.017,88,8)
 for j in range(6):
  a=T*j/6
  def local(u,v):return (x+r*(u*cos(a)-v*sin(a)),y+r*(u*sin(a)+v*cos(a)))
  p=curve(local(.16,0),local(.38,.139),local(.51,.14),local(.836,-.031),14)
  ribbon(m,p,z+.023,lambda t:r*(.046+.048*(2*t-1)**2),.02)
  ribbon(G,p,z+.043,r*.014,.004,False,6)
 cyl(D,x,y,z,.251*r,.056,.009,40)
 ring(G,x,y,z+.049,r*.237,r*.048,.015,.004,40)
 screw(x,y,z+.057,r*.124)


