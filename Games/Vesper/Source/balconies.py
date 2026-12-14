# Lantern houses, projecting cornices and suspended drop handles
def spear(x,y,z,l,m=G,r=.027):
 line(m,[(x,y,z),(x,y+l,z)],r,9)
 for d in [0,1]:pearl(m,x,y+d*l,z,r*1.6,n=12)
def temple(rear):
 plate(MA if not rear else AB,0,0,-.012,1.674,2.74,.036,.128)
 contour(G,0,0,.023,1.605,2.684,.097,.017,6)
 for d in sides:
  for u in sides:
   ivy(d*.739,u*1.251,.033,.545,-d,-u,GT,CA if rear else MI,0)
   screw(d*.758,u*1.287,.034,.04)
 mihrab(0,-.963,.047,1.305,2.112,ON,4,G,True)
 mihrab(0,-.822,.081,1.062,1.809,RD if not rear else MA,3,GT,False)
 mihrab(0,-.719,.109,.957,1.555,TO,0,D,False)
 for i in range(-3,4):
  x=i*.12
  h=.73-(i/3)**2*.196
  plate(FL,x,.026,.131,.061,2*h,.011,.028)
 # cut geometric screen of interlocking eight pointed stars
 for i in range(-2,3):
  for j in range(-3,4):
   x=i*.172;y=j*.173-.031
   if j==3 and abs(i)==2:continue
   gild(x,y,.16,.089,.089,.018,D)
   diamond(G,x,y,.163,.028,.048)
   if (i+j)%2==0:stud(x,y,.158,.026,D)
 for d in sides:
  spear(d*.585,-.918,.143,1.421,G,.036)
  for h in [-.844,-.728,.252,.395]:ellipse(B,d*.585,h,.147,.079,.052,.074,0,14,9)
 for y,w in [(-.907,1.44),(-.789,1.32),(-1.018,1.506)]:
  plate(B,0,y,.084,w,.138,.192,.028,.018)
  plate(G,0,y-.021,.261,w+.016,.032,.024,.015)
 filigree(0,-.903,.279,1.392,7,.059,GT,MA,0)
 filigree(0,-1.181,.048,1.318,5,.081,G,PF,0)
 gem(0,1.153,.067,.097,SA,n=19)
 if rear:return
 # Spun hinge for the swing handle
 medallion(0,.294,.178,.331,AB)
 wire(G,0,.294,.279,.266,.019)
 gems(G,0,.294,.277,.219,16,.027)
 cyl(D,0,.294,.263,.162,.193,.024,40)
 wire(G,0,.294,.421,.161,.022,40)
 gem(0,.294,.45,.126,MD,n=26)
 for d in sides:
  line(G,[(.19*d,.265,.337),(.19*d,.157,.339),(.19*d,.071,.386)],.049,12)
  pearl(B,.19*d,.069,.39,.081,n=16)
for d in sides:
 at('wind'+str(d));temple(False)
 group('handle'+str(d),'wind'+str(d),(0,.069,.394))
 wire(B,0,-.319,0,.319,.064,72,14)
 wire(G,0,-.319,.039,.319,.031,76,10)
 for k in range(-4,5):
  x,y=polar(-.319,k,24)
  pearl(MA,x,y-.319,.007,.072,n=13)
  pearl(G,x,y-.319,.062,.026,n=10)
 line(B,[(-.264,0,0),(.264,0,0)],.049,12)
 for s in sides:pearl(G,.264*s,0,0,.058,n=16)
 at('bay'+str(d));temple(True)
 # Carved bezels for the two wing instruments.
 at('end'+str(d))
 plate(B,0,0,0,5.387,2.742,.056,.117,.008)
 plate(UL if d==1 else MA,0,0,.049,5.321,2.682,.047,.099,.009)
 contour(G,0,0,.096,5.253,2.614,.098,.014,6)
 contour(GT,0,0,.096,5.126,2.495,.082,.007,5)
 for j in sides:
  for k in sides:
   screw(j*2.596,k*1.267,.096)
   ivy(j*2.52,k*1.202,.098,.53,-j,-k,G,CA if d==-1 else BL,0)
 group('witness'+str(d),'end'+str(d),(0,1.152,.121))
 badge(0,0,0,.089,AB)
 shard(MI,0,0,.029,.053)

