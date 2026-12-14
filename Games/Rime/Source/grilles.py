# The two laser-cut reading plates sit directly in the velvet of the folding leaves.
pitch=.418
for k in range(2):
 parent='desk'+str(3-2*k)
 metal=G if k==0 else S
 face='garnet' if not k else 'sea'
 at(parent)
 cyl('velvet',0,0,.078,1.726,.015,.004,100)
 ring(B,0,0,.091,1.817,.072,.086,.01,108)
 ring(G,0,0,.159,1.822,.032,.031,.007,108)
 ticks(G,0,0,.109,1.74,60,.018,.089,.021,5)
 for d in [-1,1]:
  sprig(d*2.221,.028,.093,0,1.452,.957)
  sprig(d*2.221,-.028,.093,0,-1.452,.957)
  mount(icecols[2*k],d*2.189,0,.089,.168)
  for j in [-1,1]:star(I,d*1.709,j*1.564,.086,.187,.029)
 # animated in case coordinates. The top is towards the hinge.
 group('plate'+str(k),'case',((-1 if not k else 1)*7.38,0,1.118),(0,0,-H if k==0 else H))
 ring(metal,0,0,0,1.634,.139,.074,.007,120)
 ring(face,0,0,.07,1.606,.083,.009,.003,112)
 beads(metal,0,0,.079,1.566,60,.021)
 for n in range(4):
  t=n*H
  # Four bridge plates between the square aperture and circular rim
  def q(x,y):return x*cos(t)-y*sin(t),x*sin(t)+y*cos(t)
  poly=[q(1.5*cos(a),1.5*sin(a)) for a in np.linspace(pi*.25,pi*.75,36)]+[q(-1.057,1.045),q(1.057,1.045)]
  shape(face,poly,0,.059,.008)
  x,y=q(0,1.272);crest(1-k,x,y,.073,.156)
  for d in [-1,1]:
   for j in range(4):
    x,y=q(d*(.341+j*.165),1.28-.011*j*j);lozenge(metal,x,y,.057,.053,.056)
 frame(metal,0,0,.063,2.103,2.103,.014,.012)
 for i in range(25):
  x,y=grid(i,5,5,pitch)
  if i not in art['masks'][k]:
   box(face,x,y,0,pitch,pitch,.055,.008,.01)
   lozenge(metal,x,y,.057,.052,.064)
  else:
   for d in [-1,1]:
    box(metal,x+d*.188,y,0,.042,pitch,.049,.005)
    box(metal,x,y+d*.188,0,.336,.042,.049,.005)
   frame(metal,x,y,.047,.357,.357,.009,.013)
 arrow(0,1.55,.098,.088,0,'lamp')
# the bronze music stand
at('rear')
cyl(W,0,0,.069,1.899,.055,.018,124)
ring(B,0,0,.105,1.843,.153,.146,.027,108)
wire(G,0,0,.245,1.787,.026,120)
ticks(G,0,0,.177,1.675,56,.017,.115,.027,7)
for i in range(25):
 x,y=grid(i,5,5,pitch)
 group('pin'+str(i),'rear',(x,y,.125))
 cyl(K,0,0,0,.186,.035,.005,28)
 cyl(E,0,0,.028,.163,.018,.004,24)
 pips(art['pips'][i],0,0,.049,.092,'amber',.03)
for i,d in enumerate([-1,1]):
 at('rear')
 for j in [-1,1]:
  sprig(2.129*d,j*1.585,.103,d*1.556,0,.977)
  sprig(3.711*d,j*1.389,.103,0,-j*1.206,.62)
 for r in [.962,1.057]:wire(G,2.791*d,.196,.116,r,.016)
 group('lever'+str(i),'rear',(2.791*d,.196,.107))
 gear(0,0,0,.889,29,G if i==0 else S)
 cyl('garnet' if not i else 'sea',0,0,.041,.554,.074)
 wire(G,0,0,.119,.535,.019)
 crest(1-i,0,0,.138,.362)
 mount(R,0,-.674,.055,.136)
 at('rear')
 for j in range(5):
  group('light%d_%d'%(i,j),'rear',(d*2.814+(j-2)*.394,-1.095,.111))
  medallion(0,0,0,.167,N);pips(j+1,0,0,.081,.076,I,.024)
for i,d in enumerate([-1,1]):
 group('block'+str(i),'rear',(d*1.416,1.394,.099))
 box(B,0,0,0,.336,.942,.214,.026,.097)
 box(G,0,0,.212,.231,.88,.039,.009,.08)
 mount('ice',0,-.201,.253,.099)

