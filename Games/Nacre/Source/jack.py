# Two synchronized scissor stacks carry a rocking stage.
group('lift','case',(0,-.56,1.377))
plate(N,0,0,-.004,3.68,2.033,.029,.074,.009)
for s in [-1,1]:
 at('lift')
 plate(D,0,s*.648,.014,3.555,.218,.047,.077,.01)
 plate(INK,0,s*.648,.051,3.494,.135,.027,.058,.006)
 for j in range(4):
  x=(-1)**j*.824
  # Each crossed pair is assembled in two planes, with a through pin at the centre.
  group('scissor%d_%d'%(s,j),'lift',(x,s*.648,.09+.072*(j//2)))
  for k in [-1,1]:
   group('strut%d_%d_%d'%(s,j,k),'scissor%d_%d'%(s,j),(0,k*.038*(-1 if j>1 else 1),0),(0,k*.04365,0))
   plate(B,0,0,-.034,1.714,.066,.068,.029,.009)
   for t in [-1,1]:
    cyl(D,t*.825,0,-.034,.026,.072,.005,12)
    for q in [-1,1]:dash(G,t*.11,q*.033,t*.73,q*.033,.019,.006)
  at('scissor%d_%d'%(s,j))
  line(D,[(0,-.095,0),(0,.095,0)],.032,16)
  for t in [-1,1]:pearl(G,0,t*.096,0,.033,None,12)
  if j>=2:continue
  group('shoe%d_%d'%(s,j),'lift',(x*2,s*.648,.078))
  plate(B,0,0,-.035,.139,.193,.064,.028,.012)
# The captive platform slides above the crossing arms
group('platform','lift',(0,0,.257))
plate(B,0,0,-.023,3.573,1.787,.049,.248,.01)
plate(N,0,0,.018,3.545,1.764,.036,.235,.009)
contour(G,0,0,.051,3.468,1.686,.187,.012)
for x in [-1.433,1.433]:
 crest(x,0,.057,.164)
 for s in [-1,1]:
  u=x*.976;v=.418*s
  for j in range(3):bridge(AU if j==1 else TQ,u,v,.054,.142+.072*j,.179,pi-.179,.007,17)
for s in [-1,1]:
 for j in range(4):
  dx,dy=polar(.127,j+.37,4)
  sparkle(.872*s+dx,.531+dy,.056,.051,Z)
 for u in [-1,1]:
  dash(G,-1.26,.726*s+.051*u,1.26,.726*s+.051*u,.056,.007)
  for j in range(8):
   bridge(AU if u==1 else TQ,-1.12+.318*j,.621*s,.054,.143+.024*u,.104+(pi if s<0 else 0),pi-.104+(pi if s<0 else 0),.006,14,5)
 lathe(B,0,s*.113,[(.076,.044),(.071,.068),(.039,.081),(.047,.159),(.074,.184)],24)
group('calf','platform',(0,0,.411),(0,.057,0))
animal(True)

