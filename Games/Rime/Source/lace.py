import random,json
random.seed(71931)
w,h=7,4
def neighbors(i):
 for j in [i-1,i+1,i-w,i+w]:
  if 0<=j<w*h and abs(i%w-j%w)+abs(i//w-j//w)==1:yield j
def border(i):
 a=i+i//w
 return [(a,a+1),(a+1,a+w+2),(a+w+1,a+w+2),(a,a+w+1)]
edges=sorted(set(e for i in range(w*h) for e in border(i)))
cells=[[edges.index(e) for e in border(i)] for i in range(w*h)]
def loop(es):
 v=es[0][0];q=[v]
 while es:
  e=next((p for p in es if v in p),None)
  if not e:return None
  es.remove(e);v=sum(e)-v
  if v in q:return q if q[0]==v and not es else None
  q.append(v)
def unique(clues):
 constraints=[(c,[v]) for c,v in zip(cells,clues) if v!=-1]+[([i for i,e in enumerate(edges) if p in e],[0,2]) for p in range(40)]
 def check(st):
  while True:
   sk=False;best=99;probe=-1
   for c,opt in constraints:
    q=[i for i in c if st[i]==-1];n=len(q);a=sum(st[i]==1 for i in c)
    p=[v-a for v in opt if a<=v<=a+n]
    if not p:return 0
    if n and (p[-1]==0 or p[0]==n):
     for j in q:st[j]=int(p[-1]>0)
     sk=True
    elif n and n<best:best=n;probe=q[0]
   if not sk:break
  if probe<0:
   active=[e for i,e in enumerate(edges) if st[i]]
   return int(bool(active and loop(active)))
  t=st[:];st[probe]=1;t[probe]=0
  return check(st)+check(t)
 return check([-1]*len(edges))==1
while True:
 a={random.randrange(28)}
 while len(a)<17:a.add(random.choice(list(neighbors(random.choice(sorted(a))))))
 e=set()
 for i in a:e.symmetric_difference_update(border(i))
 if len(e)<32:continue
 path=loop(sorted(e))
 if path and 0 in path:
  c=[len(set(border(i))&e) for i in range(28)]
  if unique(c):break
for j in random.sample(range(28),28):
 if c.count(-1)==5:break
 v=c[j];c[j]=-1
 if not unique(c):c[j]=v
print(path,c)
json.dump({'path':path,'clues':c,'cells':cells,'edges':edges},open('lace.json','w'))

