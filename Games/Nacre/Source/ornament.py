J='pool';H='pearl';M='opal';Q='night';U='amber';pink='carmine';V='iris';F='fern'
P=pi/2
def face(name,parent,a,r,h):
 group(name,parent,(r*sin(a),-r*cos(a),h),(P,0,a))
def curl(m,pts,z,w,n=22,s=8):
 path=curve(*pts,n)
 line(m,[(x,y,z) for x,y in path],w,s)
 return path
def gem(x,y,z,r,m=J,d=.65,metal=G,n=36):
 cyl(D,x,y,z-min(.019,r*.38),r*1.09,r*.24+min(.019,r*.38),.1*r,n)
 wire(metal,x,y,z+r*.245,r*.91,r*.103,n,8)
 pearl(m,x,y,z+r*.213,r*.823,r*d,n)
def ellipse(m,x,y,z,rx,ry,rz,a=0,n=26,steps=14):
 rows=[]
 for j in range(1,steps):
  b=(j/steps-.5)*pi
  rows.append([(x+cos(b)*(u*cos(a)-v*sin(a)),y+cos(b)*(u*sin(a)+v*cos(a)),z+sin(b)*rz) for i in range(n) for u,v in [(rx*cos(T*i/n),ry*sin(T*i/n))]])
 join(m,rows)
def arc(m,r,w,z,h,amin,amax,b=.01,n=64):
 b=min(b,h*.42,w*.42)
 join(m,[[(sin(a)*d,cos(a)*d,t) for d,t in [(r-w+b,z),(r-b,z),(r,z+b),(r,z+h-b),(r-b,z+h),(r-w+b,z+h),(r-w,z+h-b),(r-w,z+b)]] for a in [amin+i*(amax-amin)/n for i in range(n+1)]])
def swage(m,x,y,z,w,h,c,t):
 p=[]
 for j in range(4):
  a=j*P;s=1 if j in [0,3] else -1;l=1 if j<2 else -1
  for i in range(9):
   b=a+i*P/8;p.append((x+(w/2-c)*s+c*cos(b),y+(h/2-c)*l+c*sin(b),z))
 line(m,p+p[:2],t,8)
def foliage(m,path,z,width,ht,vein=G,div=8):
 def b(t):return .014+sin(t*pi)**.76*(1.19-.42*t)
 ribbon(m,path,z,lambda t:width*b(t),lambda t:ht*b(t),True)
 if vein:line(vein,[(x,y,z+ht*b(i/(len(path)-1))) for i,(x,y) in enumerate(path[:-2])],min(.009,width*.095),5)
def scroll(x,y,z,s,a=0,mat=G,w=.017,flip=1):
 path=[]
 for i in range(49):
  u=i/48;b=a+flip*u*2.91*pi
  r=s*(1-.91*u)
  path.append((x+r*cos(b),y+r*sin(b)))
 ribbon(mat,path,z,lambda t:w*(1.26-t*.7),w,False,8)
 pearl(mat,*path[-1],z,w*1.65,w,12)
 return path[0]
def bloom(x,y,z,r,n,mat,tint=I,detail=1):
 # A collet and a thin backing hold the cupped enamel to the plate.
 cyl(D,x,y,z-.017,r*.312,.023+.035*r,.004,28)
 # Cupped, fluted enamel petals with a folded gold lip and chased midrib
 for i in range(n):
  a=i*T/n;sa=sin(a);ca=cos(a)
  rows=[];rim=[];mid=[]
  l=28 if detail else 15
  for k in range(l+1):
   u=k/l;t=pi*u
   d=r*(.085+.914*u)
   w=.838*r*sin(pi/n)*(.006+sin(t)**.58)*(.42+.69*u)
   ht=r*(.044+.096*sin(t)+.084*u**4)
   def p(b,f=0):return (x+sa*d+ca*w*b,y+ca*d-sa*w*b,z+ht+r*(.046*b*b+.031*math.cos(b*2*pi))*sin(t)+f)
   row=[p(cos(T*j/16),r*.034*sin(T*j/16)) for j in range(16)]
   rows.append(row);rim.append([p(-1),p(1)]);mid.append(p(0,r*.034))
  join(mat,[row[::-1] for row in rows])
  line(G,[p[0] for p in rim]+[p[1] for p in rim[-2::-1]],r*.023,8)
  if detail:line(tint,mid[2:-3],r*.014,6)
 cyl(B,x,y,z+.033*r,.332*r,.164*r,.026*r,32)
 wire(G,x,y,z+.193*r,.308*r,r*.033,48)
 for j in range(12):
  v,b=polar(r*.254,j,12);pearl(I,x+v,y+b,z+.213*r,r*.039,r*.041,10)
 gem(x,y,z+.174*r,.193*r,U if mat!=I else R,.65,n=22)
def glyph(k,x,y,z,r,m=I):
 # Cross, trefoil triangle, square, six pointed star
 if k==0:
  path=[(1,.34),(.34,.34),(.34,1),(-.34,1),(-.34,.34),(-1,.34),(-1,-.34),(-.34,-.34),(-.34,-1),(.34,-1),(.34,-.34),(1,-.34)]
  shape(m,[(x+r*a,y+r*b) for a,b in path],z,.008)
 elif k==3:star(m,x,y,z,r,.009,6,f=.52)
 else:shape(m,[(x+a,y+b) for i in range(k+2) for a,b in [polar(r,i+(.5 if k==2 else 0),k+2)]],z,.009)
def wrap(name,r,anchor,offset=0):
 for (p,m),(v,f) in buf.items():
  if p==name:
   for j,(x,y,z) in enumerate(v):
    a=x/r;v[j]=((z+r)*sin(a),y-offset,(z+r)*cos(a)-anchor)
def sectors(m,r,w,z,h,pieces,skip=.04):
 for i in range(pieces):arc(m,r,w,z,h,i*T/pieces+skip,(i+1)*T/pieces-skip,.007,max(4,92//pieces))
def radial(x,y,a):
 return x*cos(a)-y*sin(a),x*sin(a)+y*cos(a)
flowers=[(5,pink),(3,'azure'),(6,I),(4,V)]
sequence=[1,3,0,2]
