exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
from clm import climb
r,D=bat.score('00b332a4',[open(S+'/keep/hj_00b332a4.cpp').read()],fl=['-O2']); bat.show('00b332a4',D[0],900)
best=99
A=['p->m_44 = 0x80000000;','p->m_60 = 0;','p->m_64 = 0;','p->m_76 = 0;']
for t60,t64,t76,t44 in itertools.product(('int','void*','float'),('long long','u64'),('int','u32','void*'),('u32','int')):
  h='#include "wkc2.h"\nstruct M8 { char z[44]; %s m_44; char y[12]; %s m_60; %s m_64; int x; %s m_76; }; extern "C" void* memset(void*, int, unsigned long) __asm__("fn_00bc80a0");\n'%(t44,t60,t64,t76)
  V=[]
  for o in itertools.permutations(A):
    V.append(h+'void f(M8* p) { memset(p, 255, 88); %s }\n// as ._Z1fP2M8 00b329e8\n'%' '.join(o))
    V.append(V[-1].replace('p->m_76 = 0;','p->m_76 = (%s)p->m_64;'%t76)); V.append(V[-2].replace('memset(p, 255, 88);','memset(p, 255, 88); long long zz = 0;').replace('m_64 = 0','m_64 = zz').replace('m_76 = 0','m_76 = (%s)zz'%t76))
  r,D=bat.score('00b329e8',V,fl=['-O2']); m=min(r)
  if m<best: best=m; k=r.index(m); print(m,t60,t64,t76,t44); bat.show('00b329e8',D[k],300) if m else 0; open(S+('/keep/hj_%s.cpp' if m else '/gm/u2_%s.cpp')%'00b329e8','w').write(V[k])
  if m==0: break
