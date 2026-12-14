# The lantern: a pierced copper globe with a glass chimney, hung from its ring
group('lantern','case',(-3.0,1.75,8.35))
wire(G,0,0,-.06,.07,.016,20)
lathe(C,0,0,[(.0,-.1),(.05,-.12),(.08,-.16),(.12,-.2),(.24,-.26),(.33,-.32),(.35,-.36),(.0,-.36)],36)
for k in range(12):
 a,b=polar(.27,k,12);pearl(G,a,b,-.29,.025,None,8)
# copper cage of leaf-shaped piercings around a glass chimney
lathe('crystal',0,0,[(.2,-.38),(.24,-.5),(.25,-.75),(.22,-.92)],32)
for k in range(10):
 a=T*k/10
 pts=[(.31*sin(pi*t)**.6*cos(a+.35*sin(pi*t*2))*1.0+0,.31*sin(pi*t)**.6*sin(a+.35*sin(pi*t*2)),-.36-.6*t) for t in np.linspace(0,1,14)]
 pts=[((.3+.03*sin(pi*t))*cos(a+.3*sin(2*pi*t)),(.3+.03*sin(pi*t))*sin(a+.3*sin(2*pi*t)),-.36-.6*t) for t in np.linspace(0,1,16)]
 line(C,pts,.018,5)
 pts=[((.3+.03*sin(pi*t))*cos(a-.3*sin(2*pi*t)),(.3+.03*sin(pi*t))*sin(a-.3*sin(2*pi*t)),-.36-.6*t) for t in np.linspace(0,1,16)]
 line(B,pts,.012,5)
for z,r in [(-.37,.33),(-.66,.33),(-.95,.31)]:wire(G,0,0,z,r,.02,40)
lathe(C,0,0,[(.0,-.96),(.32,-.96),(.3,-1.02),(.2,-1.07),(.1,-1.1),(.04,-1.2),(.0,-1.26)],36)
pearl('maple',0,0,-1.27,.05,.06,12)
group('flame','lantern',(0,0,-.9))
cyl(K,0,0,-.04,.08,.06,.01,16)
cyl('paper',0,0,.02,.015,.05,.003,8)
lathe('flame',0,0,[(.0,.06),(.035,.09),(.04,.13),(.025,.19),(.0,.26)],16)
# finale petals: six copper leaves of the cap that unfold
for k in range(6):
 group('petal%d'%k,'lantern',(0,0,-.34),(0,0,T*k/6))
 shape(C,[(.1,-.06),(.34,-.05),(.36,0),(.34,.05),(.1,.06)],-.0,.02,.006)
 at('lantern')
at('case')
