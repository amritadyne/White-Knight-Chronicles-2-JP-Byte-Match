import nk2; from nk2 import *
from mam import main
import mab
mab.F.clear()
L=['h->w4 = x;','B->lo = base;','h->cur = b;','h->first = b;','B->hi = base + size;']
o0={k:v[0] for k,v in O.items()}; o0['or']=O['or'][0] if 0 else nk2.O['or'][0]
P=[]
import nk3
o0['or']=nk3.O['or'][37]; o0['t_w48']='Bk*'
bases=[]
for how_ in ('init','ctor','ctorb'):
  for w in ('Bk*','u32'):
    bases.append(b3(dict(o0,how=how_,t_w48=w,tl=T1)))
for z in bases:
 for p in itertools.permutations(range(5)):
  for bl,bh in (('b','b'),('h->first','h->first'),('h->cur','h->cur'),('b','h->first'),('h->first','b'),('b','h->cur')):
    ok=True; st=[]
    for i in p:
      s=L[i]
      if i==1: s=s.replace('B',bl)
      if i==4: s=s.replace('B',bh)
      for q,j in (('h->first->',3),('h->cur->',2)):
        if q in s and p.index(j)>p.index(i): ok=False
      st.append(s)
    if ok and (bl,bh)!=('b','b'): P.append(z.replace(T1,' '.join(st)))
print(len(P))
mab.C('00b89f90','P2Hpjjj',*P)
if __name__=='__main__': main()
