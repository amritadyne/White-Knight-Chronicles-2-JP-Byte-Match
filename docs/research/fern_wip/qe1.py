import re,itertools
import pv2
from pv2 import *
h=B['00ac8030'][0]; h=h[:h.index('void f()')]; F.clear(); a='00ac8030'
h=re.sub(r'struct M \{ u64 z\[5\]; \};','struct M { u64 z[5]; }; struct M2 : M {};',h)
L=[]
Rg='(volatile u32*)&g'
for ty,mk,mt in (('M*','M2* q = (M2*)m;',''),('M2*','M* q = m;',''),('void*','M* q = (M*)m;',''),('M*','void* q = m;',''),('u32','M* q = (M*)m;',''),('M*','u32 q = (u32)m;','')):
  for A1,A2,A3,A4,A5 in itertools.product('mq',repeat=5):
    for ld_ in ('if (ld(%s)) return;'%Rg,):
      for pl in (0,1):
        ini='%s m = (%s)fn_00ab6da8(40, 0x10420000, 3); '%(ty,ty)
        c='fn_00adf308((M*)%s, "s_mediaListLock"); '%A1
        b=(ini+mk+' '+c if pl==0 else ini+c+mk+' ') if not(pl==1 and A1=='q') else None
        if not b: continue
        for k in ('if (!cas(%s, 0, (u32)%s) && %s) { fn_00adfefc((M*)%s); fn_00ab6ca0((void*)%s, 0x10420000, 3); }'%(Rg,A2,A3,A4,A5),'if (!t7(&g, (M*)%s) && %s) { fn_00adfefc((M*)%s); fn_00ab6ca0((void*)%s, 0x10420000, 3); }'%(A2,A3,A4,A5)):
          L.append(h+'void f() { '+ld_+' '+b+k+' }')
print(len(L)); random.seed(1); random.shuffle(L); add(a,L[:1100]); run(1100)
