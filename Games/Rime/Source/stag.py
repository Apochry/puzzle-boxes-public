# The White Hart. Sections along a sculpted spine in the sagittal plane.
def smoothpath(ctrl,n=6):
 out=[]
 for i in range(len(ctrl)-1):
  p,a,b,q=[np.asarray(ctrl[j],dtype=float) for j in [max(i-1,0),i,i+1,min(i+2,len(ctrl)-1)]]
  for t in np.arange(n)/n:
   out.append(a+.5*t*(b-p+t*(2*p-5*a+4*b-q+t*(-p+3*a-3*b+q))))
 return out+[np.asarray(ctrl[-1],dtype=float)]
def sweep(m,sections,k=22,n=6):
 # sections are (x,y,height, lateral radius, depth in the meridian)
 path=smoothpath(sections,n);loops=[]
 for i,(x,y,z,w,d) in enumerate(path):
  dx,dy,dz=path[min(i+1,len(path)-1)][:3]-path[max(i-1,0)][:3]
  a=atan2(dz,dx)
  loops.append([(x-sin(a)*sin(t)*d,y+w*cos(t),z+cos(a)*sin(t)*d) for j in range(k) for t in [T*j/k]])
 join(m,loops)
def horn(m,path,n=12):
 rows=smoothpath(path,5);loops=[];ax=Vector((0,1,0))
 for j,(x,y,z,r) in enumerate(rows):
  tangent=Vector((rows[min(j+1,len(rows)-1)]-rows[max(j-1,0)])[:3]).normalized()
  a=tangent.cross(ax).normalized();ax=a.cross(tangent)
  loops.append([tuple(Vector((x,y,z))+float(r)*(cos(i*T/n)*a-sin(i*T/n)*ax)) for i in range(n)])
 join(m,loops)
# Tiered pedestal
group('plinth','lid',(0,.03,.59))
for m,z,r,h in [(D,.002,2.449,.089),(G,.086,2.407,.065),(N,.135,2.328,.123),(B,.244,2.236,.052),(E,.281,2.209,.077)]:
 cyl(m,0,0,z,r,h,.013,120)
ticks(G,0,0,.362,2.16,120,.025,.173,.01,5)
for r in [1.884,1.97,2.182]:wire(G,0,0,.361,r,.014,144)
for i in range(24):
 u,v=polar(1.824,i,24);star(I,u,v,.358,.074,.01,4,i/3)
group('hart','plinth',(0,0,.366))
run('hart')
# Lunar arch set behind the deer. A suspended crystal forest on either side.
group('arch','lid',(0,2.243,2.207),(H,0,0))
for d in [-1,1]:
 for j in range(3):
  x=d*(3.411+j*.12)
  box([B,D,G][j],x,.047,0,.115,3.498,.151,.018,.04)
  for y in [-1.493,-.941,.17,1.173,1.77]:box(G,x,y,.061,.139,.107,.159,.011)
 for j in range(9):
  t=j*.341-.929
  sprig(d*(3.362-.038*j),.11+t,.09,-.292*d,.652,.65)
for r,t,m in [(3.41,.089,B),(3.51,.033,G),(3.65,.047,G),(3.266,.025,G),(3.237,.009,I)]:arc(m,0,1.77,.068,r,0,pi,t,108)
for i in range(43):
 x,y=polar(3.583,i-21,86)
 pearl(G if i%3 else 'lamp',x,y+1.77,.071,.043,.039,14)
for i in range(17):
 a=(i+.5)*pi/17
 line(G,[(r*cos(a),1.77+r*sin(a),.063) for r in [3.259,3.405]],.016)
 if i not in [3,4,5,6,7,8,9,10,11,12]:
  x,y=3.253*cos(a),1.77+3.253*sin(a)
  l=.21+.37*sin(i*2)**2
  line(B,[(x,y,.058),(x,y-l,.058)],.009)
  star('lamp',x,y-l,.064,.115,.021)
# Pierced tines in the patterned band
for j in range(52):
 a=(j+.5)*pi/52
 shape(R if j%2 else E,[(r*cos(a+t),1.77+r*sin(a+t)) for r,t in [(3.291,0),(3.36,.034),(3.413,0),(3.36,-.034)]],.059,.054,.004)
for d in [-1,1]:
 group('mountain'+str(d),'lid',(d*3.52,0,.615))
 # miniature enamel spruce
 for j,(u,v,h) in enumerate([(.18,1.053,2.796),(-.544,.361,1.963),(.454,-.679,1.445),(-.327,-1.332,1.032),(.731,.627,1.592)]):
  x=d*u
  cyl(B,x,v,0,.071,h*.9,.016)
  for k in range(6):
   r=h*(.189-.021*k);z=h*(.088+.125*k)
   def skirt(rad,ht,scallop):
    return [(x+cos(a)*rad*(1+.11*sin(10*a)),v+sin(a)*rad*(1+.11*sin(10*a)),ht+scallop*(sin(10*a)-1)*h*.019) for a in [t*T/40 for t in range(40)]]
   join(E if k%2 else 'fir',[skirt(r,z,1),skirt(r*.731,z+h*.064,.52),skirt(r*.37,z+h*.179,.13),skirt(.003,z+h*.283,0)])
   join('snow',[skirt(r*1.006,z+.018,1),skirt(r*.922,z+.018+h*.034,.73),skirt(r*.506,z+.018+h*.168,.28),skirt(.003,z+h*.303,0)])
   for i in range(4):
    a=(i+.25*k)*H
    pearl('lamp' if (i+j+k)%3==0 else G,x+r*cos(a),v+r*sin(a),z,.027 if j else .039,None,10)
  pearl(G,x,v,h*1.012,.05,.129)
at('lid')
for d in [-1,1]:
 for j in [-1,1]:
  sprig(d*1.612,j*2.987,.618,d*1.769,0,1.171)
  sprig(d*1.691,j*2.938,.621,d*.961,-j*.739,.783)
for i in range(9):snow((i-4)*.348,-2.947,.627,.141 if i%2==0 else .084,G)

