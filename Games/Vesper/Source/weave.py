# The carpet loom. Gilt staples across a crimson flatweave, with working silk bobbins.
face('stage','trunk',pi,2.858,1.015)
group('folio','stage',(0,0,.526))
group('loom','folio',(0,1.596,0))
plate(D,0,0,0,7.066,3.192,.067,.126,.017)
plate(EB,0,0,.046,6.974,3.098,.073,.109)
contour(G,0,0,.121,6.904,3.041,.091,.016)
plate(RD,0,0,.105,5.06,2.981,.041,.056,.009)
plate(UL,0,0,.131,4.862,2.691,.032,.032,.008)
contour(GT,0,0,.162,4.433,2.396,.039,.008)
for s in sides:
 for i in range(16):
  x=(i-7.5)*.302
  rosette(x,s*1.402,.146,.086,6,GT,I if i%2 else VI,0)
  gild(x,s*1.404,.154,.15,.082,.006,GT)
 for j in range(10):
  y=(j-4.5)*.252
  diamond(MD if j%2 else E,s*2.326,y,.164,.084,.101)
  gild(s*2.326,y,.179,.084,.101,.006,GT)
  stud(s*2.326,y,.177,.026)
 for j in range(7):
  diamond(MD,s*2.641,(j-3)*.39,.137,.071,.117)
  stud(s*2.641,(j-3)*.39,.144,.023)
 for j in range(38):
  x=(j-18.5)*.124
  dash(GT,x,1.187*s,x+.071,1.295*s,.165,.007,5)
for j in range(28):
 x=(j%7-3)*.627;y=(1.5-j//7)*.591
 at('loom')
 for k,kind in enumerate([E if (j+j//7)%2 else MA,RD,AB]):
  w=.361-k*.057
  diamond(kind,x,y,.167+k*.011,w,.931*w,.012)
 gild(x,y,.193,.281,.261,.007)
 for d in sides:
  for u in sides:diamond(GT,x+.184*d,y+.168*u,.186,.023,.043)
 group('pin'+str(j),'loom',(x,y,.196))
 cyl(D,0,0,0,.177,.047,.008,34)
 cyl(EB,0,0,.044,.15,.018,n=34)
 wire(G,0,0,.052,.158,.009,38)
 cyl(B,0,0,.046,.088,.123,.012,30)
 # lacquered caps. Turquoise right angle vs red straight
 k=1 if j in [3,18,12,17,22,25] else 0 if j in [4,15,16,14] else -1
 cyl([MD,VI,MA][k] if j not in [0,27] else SA,0,0,.148,.136,.048,.01,32)
 wire(G,0,0,.177,.133,.01,36)
 if k==1:
  trace(I,[(-.06,.07),(-.06,-.051),(.067,-.051)],.203,.017)
 elif k==0:dash(I,-.087,0,.087,0,.203,.019,8)
 elif j in [0,27]:rum(0 if j==0 else 1,0,0,.198,.093,I)
 else:stud(0,0,.192,.041,G)
for j,d in enumerate(sides):
 x=2.988*d
 at('loom')
 for t in sides:
  plate(B,x,1.031*t,.113,.741,.194,.242,.063,.017)
  plate(G,x,1.03*t,.31,.763,.067,.051,.029,.011)
  for s in sides:screw(x+s*.282,1.031*t,.361,.037)
  ivy(x-.306,1.258*t,.12,.281,1,t,GT,VI,0)
  ivy(x+.306,1.258*t,.12,.281,-1,t,GT,VI,0)
 group('spool'+str(j),'loom',(x,0,.318),(-P,0,0))
 cyl(B,0,0,-1.19,.123,2.38,.013)
 cyl(MD if d==-1 else VI,0,0,-.789,.207,1.578,.012,42)
 for s in sides:
  cyl(D,0,0,.815*s-.07,.294,.149,.026,46)
  for h in [.756,.811,.89]:wire(G,0,0,h*s,.293,.014,42)
  for h in [.713,.54,.669]:
   wire(G,0,0,h*s,.214,.016,38)
 for i in range(41):
  wire(SA if i%2 else GT,0,0,(i-20)*.025,.215,.015,42)
 for i in range(3):
  line(I,[(.23*cos(j*T/24+i*T/3),.23*sin(j*T/24+i*T/3),-.502+.998*j/74) for j in range(75)],.009,5)
 at('loom')
 group('pawl'+str(j),'loom',(x,1.319*(-d),.371))
 cyl(D,0,0,-.274,.128,.307,.012,32)
 medallion(0,0,0,.17,MA)
 rum(j,0,0,.081,.127,SA)
 at('loom')
 line(G,[(x,.56*(-d),.54),(d*2.724,.889*(-d),.44),(d*1.878,.889*(-d),.315)],.022,8)
for j in range(27):
 group('silk'+str(j),'loom')
 if j==0:
  line(SA,[(0,0,0),(.627,0,0)],.029,9)
  for d in sides:line(I,[(k*.627/36,.021*cos(k*.76+d*P),.021*sin(k*.76+d*P)) for k in range(37)],.01,5)
 else:replicas.append(('silk'+str(j),'silk0'))
 parts['silk'+str(j)].scale=(.0001,)*3

