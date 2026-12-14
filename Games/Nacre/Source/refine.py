# Plum corners on the rim. Both the seal and the underside meet the same shoulder.
at('case')
for s in [-1,1]:
 y=s*2.092
 for j in range(22):
  x=(j-10.5)*.3076
  for v in [0,1]:
   bx=x+(v-.5)*.064
   poly(AU if not v else B,[(bx-.079,y),(bx,y-.057),(bx+.079,y),(bx,y+.057)],3.68+.001*v,.005)
 for t in [-1,1]:
  x=t*3.71
  plate(B,x,y,3.679,.378,.321,.011,.114,.006)
  cyl(VS,x,y,3.69,.129,.009,.004,28)
  screw(x,y,3.699,.076)
 for h in [-.157,.157]:
  dash(G,-3.494,y+h,3.494,y+h,3.683,.007)
 for j in range(13):
  x=3.762*s;y=(j-6)*.273
  shape(B,[(x-.085,y),(x,y-.119),(x+.085,y),(x,y+.119)],3.68,.007)
  pearl(G,x,y,3.686,.027,.009,9)
at('lid')
rim(K,0,0,.001,8.025,4.74,.063,.294,.083,.009)
group('keel','lid',(0,0,.049),(pi,0,0))
plate(N,0,0,-.009,7.02,3.563,.035,.23,.009)
for k in range(2):contour(B,0,0,.024,6.914-.162*k,3.481-.159*k,.184,.007)
for s in [-1,1]:
 for t in [-1,1]:
  screw(s*3.246,t*1.502,.024,.053)
 for i in range(3):
  x=s*(1.368+.638*i);y=.479*sin(i*1.993)
  for j in range(3):bridge(G if j==0 else TQ,x,y,.029,.187+.064*j,-.524,4.973,.008,28)
  sparkle(x,y,.027,.129,NA)
 for j in range(5):bird(s*(1.05+.423*j),1.147+.147*cos(1.547*j),.028,.121,AU,-.184*s)
 cloud(2.196*s,-1.118,.027,1.156,B,s)
wire(G,0,0,.041,.984,.018,96)
wire(AU,0,0,.036,.896,.009,96)
ticks(B,0,0,.034,.878,72,.014,.153,.013,3)
star(B,0,0,.031,.762,.009,8,0,.246)
star(NA,0,0,.042,.541,.009,4)
cyl(B,0,0,.049,.152,.011,.004)
crest(0,0,.063,.123)
# Slender feet caps
at('case')
for s in [-1,1]:
 for t in [-1,1]:
  x=3.337*s;y=t*1.885
  wire(AU,x,y,.153,.259,.012,40)
  wire(G,x,y,.283,.346,.016,44)
  for j in range(12):
   u,v=polar(.271,j,12)
   pearl(INK,x+u,y+v,.215,.017,.022,9)

