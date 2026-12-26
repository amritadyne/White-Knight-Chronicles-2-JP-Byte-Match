import nq4,sys; from nq4 import *
F.clear(); OO=[]; seen=set(); random.seed(9)
OX=['mx s cv n eq port f st a b c','mx s cv eq port n f st a b c','mx cv s eq port f n st a b c','mx cv n eq port s f st a b c','n mx cv eq s port f st a b c','s mx cv eq port f n st a b c','st a b c mx s cv eq port n f','mx cv eq port s n f st a b c','n s mx cv eq port f st a b c','s n mx cv eq port f st a b c']
AL=['Sp* s','u32 s','volatile u32 s','Sp* volatile s']
import itertools
for q in range(75):
    v=['st','a','b','c']; q=['mx','cv','eq','port']; random.random()<.7 and q.insert(random.choice([0,1,1,2]),'s') or ('s' in q or q.append('s')); q.insert(random.randrange(6),'n'); q.append('f') if random.random()<.6 else q.insert(random.randrange(7),'f'); OX.append(' '.join(v+q if random.random()<.6 else q+v))
for o in OX:
 for st_ in AL[:1]:
  for ft in ('void*',):
   for vq in (0,1,2):
    h=hd2
    b=dict(base)
    if 'u32 s' in st_: b['s']='t->s = (u32)s;'
    h=h.replace('u32 mx, cv; Sp* s;','u32 mx, cv; %s;'%st_)
    if ft=='u32': h=h.replace('void* f0; void* f1; void* f2;','u32 f0, f1, f2;'); b['f']='t->f0 = (u32)x0; t->f1 = (u32)x1; t->f2 = (u32)x2;'
    if vq: h=h.replace('u32 w72, w76, w80, mx, cv;','u32 w72, w76, w80; u32 mx, cv;' if vq==1 else 'u32 w72, w76, w80; volatile u32 mx, cv;').replace('u32 eq, port;','u32 eq, port;' if vq==1 else 'volatile u32 eq, port;')
    OO.append((o,st_,ft,vq)); C('00b76218','P1RjP2Sp',h+' '.join(b[x] for x in o.split())+' return 0; }')
if __name__=='__main__':
  k=int(sys.argv[1]); L=F['00b76218'][k::3]; O3_=OO[k::3]
  from concurrent.futures import ThreadPoolExecutor
  sweep.flags(['-O3','-maltivec'])
  with ThreadPoolExecutor(2) as p: r=sorted(p.map(sweep.one,[('00b76218',2000+1000*k+i,l,s) for i,(l,s) in enumerate(L)]),key=lambda x:x[0])
  for x in r[:4]: print(x[0],O3_[int(re.search(r'_(\d+)\.cpp',x[2])[1])-2000-1000*k],x[2])
  if r[0][0]==0: sweep.keep(r[0][2],'00b76218'); print('KEPT')
