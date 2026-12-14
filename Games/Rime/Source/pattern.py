import random,itertools,json,collections,math
random.seed(32871)
pick=random.choice
def step(i,d,w,h):
 x=i%w+[0,1,0,-1][d];y=i//w+[-1,0,1,0][d]
 return x+y*w if 0<=x<w and 0<=y<h else -1
def maze(w,h):
 e=[];v=[0];stack=[0]
 while stack:
  i=stack[-1];a=[j for d in range(4) if (j:=step(i,d,w,h))>=0 and j not in v]
  if a:
   j=pick(a);v.append(j);e.append(sorted([i,j]));stack.append(j)
  else:stack.pop()
 for i in range(3):
  j=pick(range(w*h));k=step(j,pick(range(4)),w,h)
  if k>=0 and sorted([j,k]) not in e:e.append(sorted([j,k]))
 return e
def paths(s,f):
 q=collections.deque([s]);seen={s:0}
 while q:
  t=q.popleft()
  for d in range(4):
   x=f(t,d)
   if x not in seen:seen[x]=seen[t]+1;q.append(x)
 return seen
def voyage():
 while True:
  m=[maze(7,4) for _ in range(2)]
  def go(t,d):
   return tuple((j if sorted([i,j]) in m[n] else i) for n,i in enumerate(t) for j in [step(i,(-d if n else d)%4,7,4)])
  a=(21,27);q=paths(a,go)
  if len(q)<650:continue
  candidates=[b for b,v in q.items() if 14<=v<=17 and b[0]%7>=4 and b[1]%7<3 and max(b)<14]
  if not candidates:continue
  b=pick(candidates);r=paths(b,go);candidates=[c for c,v in r.items() if 20<=v<=24 and all(c[i] not in [a[i],b[i]] for i in range(2)) and min(c)>=14]
  if candidates and len(r)==len(q):return dict(mazes=m,ports=[a,b,pick(candidates)])
def lake():
 while True:
  w=6;h=5
  rock=random.sample(range(w*h),6)
  def go(t,d):
   t=list(t)
   for i in sorted(range(3),key=lambda i:t[i]*(1 if d in (0,3) else -1)):
    while (j:=step(t[i],d,w,h))>=0 and j not in rock+t:t[i]=j
   return tuple(t)
  s=tuple(random.sample([i for i in range(30) if i not in rock],3))
  q=paths(s,go)
  if len(q)<130:continue
  a=[t for t,v in q.items() if v>4];s=pick(a);q=paths(s,go)
  if len(q)<140:continue
  a=[t for t,v in q.items() if v>=14 and not set(t)&set(s)]
  if not a:continue
  t=pick(a)
  return dict(ice=s,goals=t,rock=rock)
def vista():
 p=list(itertools.permutations(range(1,5)))
 def seen(r):return sum(1 for i,n in enumerate(r) if n==max(r[:i+1]))
 boards=[]
 def fill(rows):
  if len(rows)==4:
   top=list(zip(*rows))
   rays=[list(map(seen,l)) for g in [rows,top] for l in [g,[r[::-1] for r in g]]]
   boards.append((rows,sum(rays,[])));return
  for r in p:
   if all(all(x!=y for x,y in zip(old,r)) for old in rows):fill(rows+[r])
 fill([]);rows,allr=pick(boards)
 visible=list(range(16));random.shuffle(visible)
 for i in visible[:]:
  if len(visible)==9:break
  if sum(all(q[j]==allr[j] for j in visible if i!=j) for r,q in boards)==1:visible.remove(i)
 return dict(trees=sum((list(r) for r in rows),[]),sights=[n if i in visible else 0 for i,n in enumerate(allr)])
def veil():
 def rot(i):return (4-i//5)+i%5*5
 def turn(t,k):
  for _ in range(k):t=set(map(rot,t))
  return t
 while True:
  a,b=[set(random.sample([i for i in range(25) if i!=12],12)) for _ in range(2)]
  t=list(turn(a,3)&turn(b,2))
  if len(t)!=5:continue
  random.shuffle(t)
  v=[random.randint(1,5) for i in range(25)]
  for j,i in enumerate(t):v[i]=j+1
  if sum(sorted(v[k] for k in turn(a,i)&turn(b,j))==[1,2,3,4,5] for i in range(4) for j in range(4))==1:return dict(masks=[sorted(a),sorted(b)],pips=v,code=t)
# Two-state sprung points and fixed crossings. Choose four mandatory stations and reject short routes.
def locomotive():
 for _ in range(90000):
  w=6;h=4
  # a border turn, crossover or pair of bends. 0 crosses, 1 reflects /, 2 reflects backslash
  grid=[pick([0,1,2]) for i in range(24)]
  for i,k in [(0,2),(5,2),(18,2),(23,2)]:grid[i]=k
  grid[0]=pick([0,2]);grid[23]=pick([0,2])
  def run(g,flip):
   i=0;d=1;out=[];g=g[:]
   while len(out)<48:
    out.append(i);v=g[i]
    if v:d=d^(1 if v==1 else 3)
    if i in flip:g[i]=3-g[i]
    j=step(i,d,w,h)
    if j<0:return out if i==23 and d==1 else []
    i=j
   return []
  corners=[i for i,x in enumerate(grid) if x]
  if len(corners)<11:continue
  flip=random.sample(corners,5)
  q=run(grid,flip)
  if len(q)<23 or len(set(q))<16 or not any(q.count(i)>1 for i in flip):continue
  opts=random.sample([i for i in corners if i in q],min(10,len(set(q)&set(corners))))
  if len(opts)<9:continue
  stops=list(dict.fromkeys(q))[3:-1]
  stops=sorted(random.sample(stops,4),key=q.index)
  def accept(r):
   return all(i in r for i in stops) and sorted(stops,key=r.index)==stops
  win=[]
  for bits in itertools.product([0,1],repeat=len(opts)):
   state=grid[:]
   for i,b in zip(opts,bits):
    if b:state[i]=3-state[i]
   if accept(run(state,flip)):win.append(bits)
  if len(win)>4:continue
  best=max(itertools.product([0,1],repeat=len(opts)),key=lambda t:min(sum(a!=b for a,b in zip(t,u)) for u in win))
  best=list(best)
  for j in [0,3,7]:best[j]=0
  g=grid[:]
  for i,b in zip(opts,best):
   if b:g[i]=3-g[i]
  return dict(rails=g,points=opts,flip=flip,stops=stops)
 raise ValueError('no track')
data={**voyage(),**lake(),**vista(),**veil(),**locomotive()}
json.dump(data,open('pattern.json','w'),separators=(',',':'))
print(data)

