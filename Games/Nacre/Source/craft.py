# Profiles, chased borders and maki-e relief shared across the instrument.
import bisect
from math import hypot
O='ocean';Z='nacre';Y='red';AU='foil';TQ='swell';INK='black';VS='sanguine';NA='shell';BP='blued';DP='deep';LV='dusk'
def rr(x,y,w,h,r=0,n=6,z=None):
 r=max(.0005,min(w*.499,h*.499,r))
 q=[]
 for i in range(4):
  xc,yc=x+(1 if i in [0,3] else -1)*(w/2-r),y+(1 if i<2 else -1)*(h/2-r)
  for j in range(n+1):
   a=(i+j/n)*P
   p=xc+r*cos(a),yc+r*sin(a)
   q.append(p if z==None else (*p,z))
 return q
def plate(m,x,y,z,w,h,d,r,b=.008,n=6):
 b=min(r*.81,d*.43,w*.21,h*.21,b)
 profile=[(b,0),(0,b),(0,d-b),(b,d)] if b else [(0,0),(0,d)]
 join(m,[rr(x,y,w-2*t,h-2*t,r-t,n,z+u) for t,u in profile])
def rim(m,x,y,z,w,h,d,r,t,b=.004,n=6):
 b=min(b,d*.39,t*.38)
 profile=[(b,0),(0,b),(0,d-b),(b,d),(t-b,d),(t,d-b),(t,b),(t-b,0)] if b else [(0,0),(0,d),(t,d),(t,0)]
 join(m,[rr(x,y,w-2*c,h-2*c,max(.001,r-c),n,z+u) for c,u in profile],True)
def contour(m,x,y,z,w,h,r,t=.008,n=5,q=7):
 a=rr(x,y,w,h,r,n,z);line(m,a+a[:1],t,q)
def poly(m,q,z,d=.008,b=.001):
 shape(m,q,z,d,b)
def beads(m,pts,r,depth=.8,n=10):
 for p in pts:pearl(m,*p,r,depth*r,n)
def stud(x,y,z,r=.044,m=G):
 lathe(m,x,y,[(r*.8,z-.005),(r,z),(r*.94,z+r*.39),(r*.6,z+r*.52)],18)
def dash(m,x1,y1,x2,y2,z,t=.006,q=7):
 line(m,[(x1,y1,z),(x2,y2,z)],t,q)
def band(m,pts,z,t=.006,q=7,n=16):
 path=[]
 for i in range(0,len(pts)-1,3):path+=curve(*pts[i:i+4],n)[:-1]
 path.append(pts[-1]);line(m,[(x,y,z) for x,y in path],t,q)
 return path
def accent(m,pts,z,w=.021,h=.012,n=20):
 path=[]
 for i in range(0,len(pts)-1,3):path+=curve(*pts[i:i+4],n)[:-1]
 path.append(pts[-1])
 ribbon(m,path,z,lambda a:w*(.029+sin(pi*a)**.52),lambda a:h*(.12+.88*sin(pi*a)**.8),True)
def badge(x,y,z,r,c=Y):
 cyl(D,x,y,z-.015,r,.032,.006,32)
 cyl(c,x,y,z+.013,r*.79,.013,.004,32)
 wire(G,x,y,z+.018,r*.898,r*.071,32,8)
def sparkle(x,y,z,r,m=G):
 q=[]
 for d in range(4):
  for j in range(6):
   u=j/6
   q.append((x+r*(cos(d*P)*(1-u)**2-sin(d*P)*u*u),y+r*(sin(d*P)*(1-u)**2+cos(d*P)*u*u)))
 shape(m,q,z,.009,.001)
def rivetrow(x,y,z,n,dx,dy=0,r=.031,m=G):
 for i in range(n):stud(x+i*dx,y+i*dy,z,r,m)
def bridge(m,x,y,z,r,a,b,t,n=28,q=7):
 line(m,[(x+r*cos(u),y+r*sin(u),z) for i in range(n+1) for u in [a+(b-a)*i/n]],t,q)
def trace(m,points,z,t=.007,n=6):
 line(m,[(x,y,z) for x,y in points],t,n)
def rope(x1,x2,y,z,r,loops):
 for i,m in enumerate([G,B]):
  line(m,[(x1+(x2-x1)*k/(loops*10),y+cos(.2*pi*k+i*pi)*r*.47,z+sin(.2*pi*k+i*pi)*r*.47) for k in range(loops*10+1)],r*.513,7)
def crest(x,y,z,r,m=AU):
 wire(m,x,y,z,r,.01,40)
 for j in range(3):
  a=T*j/3
  path=[(x+dx,y+dy,z) for k in range(22) for dx,dy in [radial(r*.34+r*.49*cos(k*.219),r*.49*sin(k*.219),a)]]
  line(m,path,.011,6);pearl(m,*path[-1],r*.145,.01,12)
def cloud(x,y,z,s,m=AU,mirror=1):
 # Lobed strips of gold leaf. Tangent tips curl around inset sprays.
 def loc(a,b):return (x+s*a*mirror,y+s*b)
 for i,(v,u,d,h) in enumerate([(.114,-.17,.638,.094),(.062,.148,.96,.082),(.005,-.072,1.37,.073),(-.074,.224,.53,.041)]):
  plate(m,*loc(u,v),z-.003,d*s,h*s,.014+i*.0007,h*s*.48,.002,7)
 plate(m,*loc(-.032,.077),z-.004,.578*s,.201*s,.016,.089*s,.002,8)
 for i,(u,v,h) in enumerate([(-.256,.126,.084),(-.103,.154,.113),(.07,.108,.086),(.354,.055,.077)]):
  cyl(m,*loc(u,v),z-.002,h*s,.017+.0005*i,.003,28)
  if s>.46:
   pts=[(*loc(u+h*(.046+.632*k/29)*cos(.33*k),v+h*(.046+.632*k/29)*sin(.33*k)),z+.017+.0005*i) for k in range(30)]
   line(B if m==G else G,pts,.007*s,6)
 if s>.4:
  for a,b,v in [(-.644,-.233,.005),(.146,.544,.003)]:
   dash(G,*loc(a,v),*loc(b,v),z+.014,.006*s)
def bird(x,y,z,r,m=NA,tilt=0):
 for s in [-1,1]:
  pts=[(x+u,y+v) for dx,dy in [(-.18*s,.077),(.18*s,.014),(.54*s,.653),(s,.239)] for u,v in [radial(dx*r,dy*r,tilt)]]
  accent(m,pts,z,r*.074,r*.046,15)
def scallop(x,y,z,r,mat=Z):
 for j in range(-4,5):
  a=j*.304
  path=curve(*[(x+r*u,y+r*v) for d in [.08,.38,.89,1] for u,v in [radial(.024,d-.264,a)]],12)
  ribbon(mat if j%2==0 else B,path,z,lambda t:r*(.035+.133*t)*(.08+sin(pi*t)**.47),r*.061,True)
 for s in [-1,1]:ellipse(G,x+s*r*.139,y-r*.214,z,r*.173,r*.104,r*.048,-s*.41,16,8)
def spline(rows,t):
 # Shape-preserving cubic interpolation for organic section curves.
 i=min(len(rows)-2,max(0,bisect.bisect_right([a[0] for a in rows],t)-1))
 a,b=rows[i:i+2];gap=b[0]-a[0];u=max(0,min(1,(t-a[0])/gap))
 def slope(j,k):
  p,q=rows[j],rows[j+1]
  return (q[k]-p[k])/(q[0]-p[0])
 def derivative(j,k):
  if j==0:return slope(0,k)
  if j==len(rows)-1:return slope(j-1,k)
  va,vb=slope(j-1,k),slope(j,k)
  return 2*va*vb/(va+vb) if va*vb>0 else 0
 return [(a[k]*(1+2*u)+gap*u*derivative(i,k))*(1-u)**2+(b[k]*(3-2*u)-gap*(1-u)*derivative(i+1,k))*u**2 for k in range(1,len(a))]
def localize(key,matrix):
 for (nm,mat),(v,f) in buf.items():
  if nm==key:
   for i,pt in enumerate(v):v[i]=tuple(matrix@Vector(pt))
def around(p,a):
 return Matrix.Translation(Vector(p))@Euler(a,'XYZ').to_matrix().to_4x4()
def coloradd(name,c,metal=.4,rough=.26):
 palette[name]=(c,metal,rough)
 m=mats[name]=bpy.data.materials.new(name)
 m.diffuse_color=[(int(c[i:i+2],16)/255)**2.2 for i in [0,2,4]]+[1]
 m.metallic=metal;m.roughness=rough

