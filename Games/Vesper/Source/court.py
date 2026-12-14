# The jasper lock. Five opposing tongues, each caught by two independent racks.
wards=json.load(open('wards.json'))
def groove(segments,base,tip,m):
 # partition a real pocket at each change in the cut's cross section
 h=.051
 ix={base,tip};iy={-.275,.275};rects=[]
 for x,y,x2,y2 in segments:
  l=max(base,min(x,x2)-h);r=min(tip,max(x,x2)+h);b=min(y,y2)-h;t=max(y,y2)+h
  ix.update([l,r]);iy.update([b,t]);rects.append((l,b,r,t))
 xs=sorted(ix);ys=sorted(iy)
 cells=set()
 for i,(x1,x2) in enumerate(zip(xs,xs[1:])):
  for j,(y1,y2) in enumerate(zip(ys,ys[1:])):
   x=(x1+x2)*.5;y=(y1+y2)*.5
   if not any(l<=x<=r and b<=y<=t for l,b,r,t in rects):
    cells.add((i,j))
 for i,j in cells:
  q=[(xs[i],ys[j]),(xs[i+1],ys[j]),(xs[i+1],ys[j+1]),(xs[i],ys[j+1])]
  geom(m,[(*p,.098) for p in q],[(0,1,2,3)])
  for k,(a,b) in enumerate([(0,-1),(1,0),(0,1),(-1,0)]):
   if (i+a,j+b) in cells:continue
   p1=q[k];p2=q[(k+1)%4]
   geom(B,[(*p1,.037),(*p2,.037),(*p2,.098),(*p1,.098)],[(0,1,2,3)])
   dash(GT,*p1,*p2,.097,.006,5)
def reflect_x(groupName):
 for (name,mat),(v,f) in buf.items():
  if name==groupName:
   for i,(x,y,z) in enumerate(v):v[i]=(-x,y,z)
   f[:]=[tuple(reversed(a)) for a in f]
def keybird(x,y,z,s,m):
 # jasper birds of paradise at each end of the frieze
 for j in range(4):
  k=j/3
  p=curve((x+.116,y),(x+.371,y-.137),(x+.612,y+.246*k),(x+.617+.116*k,y-.129+.264*k),14)
  leaf(p,z,.04,.025,m if j%2 else GT)
 ellipse(m,x,y,z+.02,.198,.127,.059,-.366,23,12)
 ellipse(m,x-.121,y+.107,z+.027,.094,.098,.034,0,18,10)
 pearl(G,x-.138,y+.136,z+.054,.027,n=10)
 shape(G,[(x-.211,y+.142),(x-.203,y+.089),(x-.299,y+.095)],z+.019,.022)
 for j in range(3):
  leaf(curve((x-.074,y+.032),(x+.061,y-.046),(x+.117,y+.042*j),(x+.219,y+.071*j),10),z+.076,.038,.013,GT if j%2 else MI)
 for j in range(2):
  dash(GT,x-.056+j*.061,y-.038,x-.09+j*.114,y-.183,z+.031,.008)
for d in sides:
 key='door'+str(d)
 group(key,'trunk',(0,0,3.95))
 plate(D,1.592*d,0,.008,3.178,4.656,.084,.041,.012)
 plate(MA,1.592*d,0,.081,3.132,4.614,.045,.039,.011)
 contour(G,1.592*d,0,.119,3.134,4.606,.048,.012)
 plate(AB,1.592*d,0,.117,3.025,4.504,.019,.037,.003)
 for u in sides:
  filigree(1.602*d,2.182*u,.14,2.907,11,.065,GT,MI,0)
  ivy(d*3.017,u*2.097,.142,.394,-d,-u,G,MI,0)
 for j in range(5):
  y=(2-j)*.739
  if (j%2==0)==(d<0):
   plate(ON,d*1.593,y,.134,2.967,.627,.021,.04)
   for k in sides:
    plate(B,d*1.594,y+.322*k,.147,2.97,.054,.101,.023,.008)
    dash(GT,.134*d,y+.317*k,3.051*d,y+.317*k,.245,.009)
   for i in range(4):gild((1.574+i*.395)*d,y,.16,.155,.181,.007)
  else:
   group('inlay'+str(j),key,(0,y,.14))
   plate(MA,2.214,0,.001,1.681,.635,.026,.183)
   contour(GT,2.214,0,.028,1.629,.562,.159,.009)
   keybird(1.922,-.034,.037,1,CA if j%2 else BL)
   ivy(2.896,-.202,.034,.393,-1,1,GT,MI,0)
   if d<0:reflect_x('inlay'+str(j))
   at(key)
 for u in sides:
  plate(K,d*.81,1.997*u,.136,.271,.511,.074,.105)
  contour(G,.81*d,1.997*u,.207,.256,.486,.096,.009)
 group('keeper'+str(d),key,(d*.81,0,.258))
 # relieved rack, raised above the milled cam rows.
 plate(G,0,0,.007,.081,4.104,.034,.039,.006)
 plate([VI,MD][int(d>0)],0,0,.036,.049,4.079,.019,.024,.004)
 for j in range(5):
  y=(2-j)*.739
  cyl(K,0,y,-.054,.037,.09,.004,19)
  cyl(G,0,y,.02,.088,.043,.009,26)
  gem(0,y,.058,.066,MI if d<0 else PF,.342,n=16)
 for u in sides:
  plate(B,0,u*1.938,.026,.319,.271,.039,.073)
  shape(I,[(x,y*u) for x,y in [(-.111,1.902),(0,2.039),(.111,1.902),(0,1.937)]],.064,.017)
 # a real seat keyed to the colours of the two removable finials
 group('socketFin'+str(d),'keeper'+str(d),(0,0,.034))
 cyl(D,0,0,.006,.136,.036,n=30)
 wire(G,0,0,.044,.13,.016,33)
 ring(MI if d<0 else MD,0,0,.041,.117,.038,.024,.006,28)
 cyl(ON,0,0,.046,.079,.014,n=28)
for j,(rows,cols,gate) in enumerate(wards):
 d=-1 if j%2==0 else 1
 key='slider'+str(j)
 group(key,'door'+str(d),(0,(2-j)*.739,.155))
 base,tip=-1.91,1.074
 plate(D,(base+tip)*.5,0,0,tip-base,.574,.039,.022,.007)
 plate(ON,(base+tip)*.5,0,.035,tip-base,.559,.009,.022,.003)
 seg=[]
 for i,row in enumerate(rows):
  for n in row:seg.append((-.81+.4*i,(n-1)*.172,-.81+.4*(i+1),(n-1)*.172))
 for i,col in enumerate(cols):
  for n in col:seg.append((-.81+.4*i,(n-1)*.172,-.81+.4*i,n*.172))
 seg.extend([(.81,-.172,.81,.172),(.81,(gate-1)*.172,1.166,(gate-1)*.172)])
 groove(seg,base,tip,UL if d==-1 else RD)
 for s in sides:dash(G,base+.018,s*.269,tip-.016,s*.269,.098,.011)
 for k in range(3):stud(-1.095-k*.069,0,.1,.021)
 for u in sides:
  leaf(curve((-.995,.061*u),(-1.276,.159*u),(-1.237,.23*u),(-1.453,.109*u),10),.106,.04,.019,GT)
 medallion(-1.623,0,.077,.23,AB)
 rosette(-1.623,0,.163,.203,8,GT,MI if d<0 else MD,1)
 if d==1:reflect_x(key)

