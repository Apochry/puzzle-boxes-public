# Captive puzzle lock. The bolt holds both ends on the same detent.
at('rear')
plate(INK,0,0,.05,3.175,2.538,.04,.073)
rim(B,0,0,.084,2.909,2.461,.028,.055,.039,.006)
for j in range(6):
 for k in range(5):
  x,y=(j-2.5)*.467,(2-k)*.467
  plate(N,x,y,.09,.455,.455,.019,.037,.004,3)
  contour(D,x,y,.106,.422,.422,.042,.007,3,5)
  stud(x,y,.103,.032,B)
# The starboard keeper is divided at the centre to receive the bolt
for s in [-1,1]:
 plate(B,1.681,s*.732,.077,.585,.998,.107,.041)
 plate(VS,1.681,s*.737,.169,.501,.884,.031,.093)
 plate(D,1.685,s*.728,.191,.411,.767,.033,.09)
 cyl(B,1.688,s*.748,.212,.163,.043,.007,32)
 screw(1.688,s*.748,.25,.085)
 plate(N,-1.719,s*.625,.102,.501,1.184,.09,.071)
 contour(G,-1.719,s*.625,.193,.468,1.147,.112,.007)

 for k in range(3):
  x=-1.707+s*.044*(2*(k%2)-1);y=s*(.312+.334*k)
  bird(x,y,.196,.129,NA,.33*s)
plate(N,1.742,0,.078,.634,.447,.033,.029,.009)
# Arrowheads are attached to the slot floor
for s in [-1,1]:
 for j in range(3):
  x,y=1.586+j*.125,s*.114
  dash('fire',x-.084,y,x,0,.112,.008)
grid=[[0,2,2,0],[1,4,2,2],[0,4,3,2],[0,1,2,0],[1,3,2,1],[1,5,2,1],[1,2,2,2],[1,5,2,3],[1,1,2,3],[0,0,3,2]]
for i,(axis,row,n,u) in enumerate(grid):
 t=u+(n-1)*.5
 x,y=((row if axis else t)-2.5)*.467,(2-(t if axis else row))*.467
 group('block'+str(i),'rear',(x,y,.14),(0,0,-P*axis))
 w=n*.467-.021
 mat=VS if not i else N if axis else 'bone'
 edge=G if not i else B
 plate(D,0,0,-.014,w,.444,.061,.061,.013)
 plate(edge,0,0,.042,w,.448,.048,.051,.011)
 plate(mat,0,0,.081,w-.043,.408,.041,.041,.011)
 contour(G if axis or not i else D,0,0,.122,w-.11,.347,.041,.006,3,5)
 for s in [-1,1]:
  xx=(.5*w-.128)*s
  for a in [1,-1]:
   dash(G if axis or not i else VS,xx,0,xx-s*.072,a*.082,.125,.013,6)
 if i==0:
  plate(Y,0,0,.12,.496,.278,.013,.129,.004)
  for k in [-1,1]:
   dash(G,.123,0,0,k*.104,.141,.021,8)
  dash(G,-.147,0,.109,0,.141,.022)
 else:
  mid=n==3
  if axis:
   for j in range(-2 if mid else -1,3 if mid else 2):
    for k in [0,1]:
     bridge(G if k else Z,j*.144,-.061,.123,.073+k*.03,.146,pi-.146,.008,12,5)
   for s in [-1,1]:
    stud(s*(.294 if mid else .131),.089,.126,.019,G)
  else:
   for k in range(6 if mid else 3):
    xx=(k-(2.5 if mid else 1))*.138
    for q in range(4):
     dx,dy=polar(.043,q,4)
     ellipse('red' if k%2 else N,xx+dx,dy,.124,.016,.046,.009,-q*P,9,5)
    stud(xx,0,.13,.019,G)

