from fib import *; import random,sys
random.seed(1)
T=[14,30,33,8,7,18,21,28,27,15]
warm={}
def sim(ev,push,keys):
  h=H()
  for b in ev:
    if keys.get(b,0)<0: h.ins(-.5,b); h.dec(b,keys[b])
    else: h.ins(0,b)
  q=H()
  while h.n:
    b=h.ext()
    if keys.get(b,0)<0:
      for c in push.get(b,()): q.ins(warm.get(c,0),c)
    else: q.ins(warm.get(b,0),b)
  o=[]
  while q.n: o.append(q.ext())
  return o
base=[8,4,15,11,18,21,28,24,30,33]
import collections; HIT=collections.Counter()
for it in range(400000):
  s=base[:]; push={11:[14],4:[7],24:[27]}; keys={4:-random.randint(1,3),11:-random.randint(1,3),24:-random.randint(1,3)}
  d=[]; warm.clear()
  for e in range(random.randint(0,3)):
    m=random.randint(0,2); x=90+e
    if random.random()<.5: warm[x]=-.1; d.append('warm')
    if m==0: i=random.randint(0,len(s)); s.insert(i,x); d.append(('N3',i))
    elif m==1: b=random.choice((4,11,24)); i=random.randint(0,1); push[b]=push[b][:i]+[x]+push[b][i:]; d.append(('R3',b,i))
    else: # a hot block put aside too
      i=random.randint(0,len(s)); s.insert(i,x); keys[x]=-random.randint(1,3); push[x]=[]; d.append(('hot',i,keys[x]))
  if random.random()<.3: # one of the ctor blocks visited in round 2
    b=random.choice((4,11,24)); i=s.index(b); s[i:i+1]=push[b]; d.append(('inl',b))
  if [b for b in sim(s,push,keys) if b<90]==T: HIT[(len(d),tuple(d),keys[4],keys[11],keys[24])]+=1
for h,n in sorted(HIT.items())[:12]: print(n,h)
print(len(HIT))
