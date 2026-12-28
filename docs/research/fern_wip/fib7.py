from fibs import *; import collections
H=collections.Counter(); random.seed(5)
for it in range(700000):
  s=base[:]; push={11:[14],4:[7],24:[27]}; keys={4:-random.randint(1,3),11:-random.randint(1,3),24:-random.randint(1,3)}; d=[]
  k=random.randint(0,3)
  for _ in range(k):
    i,j=random.randrange(10),random.randrange(10); s.insert(j,s.pop(i))
  for b in (4,11,24):
    if random.random()<.2:
      i=s.index(b); s[i:i+1]=push[b]; d.append(b)
  if random.random()<.25: s.insert(random.randint(0,len(s)),90)
  if [b for b in sim(s,push,keys) if b<90]==T: H[(tuple(s),keys[4],keys[11],keys[24])]+=1
print(len(H)); 
for h,n in sorted(H.items(),key=lambda x:-x[1])[:15]: print(n,h)
