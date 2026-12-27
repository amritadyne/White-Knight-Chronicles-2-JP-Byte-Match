import re,itertools
import pv2
from pv2 import *
h=B['00ac8030'][0]; h=h[:h.index('void f()')]; F.clear(); a='00ac8030'
h=re.sub(r'struct M \{ u64 z\[5\]; \};','struct M { u64 z[5]; }; struct M2 : M {}; struct M3 : M {};',h)
h+='''static inline void d1(M* m) { fn_00adfefc(m); fn_00ab6ca0(m, 0x10420000, 3); }
static inline void d2(M* m) { if (m) { fn_00adfefc(m); fn_00ab6ca0(m, 0x10420000, 3); } }
static inline void d3(M2* m) { if (m) { fn_00adfefc(m); fn_00ab6ca0(m, 0x10420000, 3); } }
static inline void d4(void* m) { fn_00adfefc((M*)m); fn_00ab6ca0(m, 0x10420000, 3); }
'''
L=[]
Rg='(volatile u32*)&g'
for tys in itertools.product(('M*','M2*','void*','u32'),('M*','M2*','void*','u32','M3*'),('M*','M2*','void*')):
  if tys[0]==tys[1]: continue
  for A1,A2 in (('m','m'),('q','m'),('m','q'),('m','w'),('q','q'),('q','w')):
   for A3,A4 in (('m','q'),('q','m'),('m','w'),('q','w'),('w','q')):
    for k in ('{ d1((M*)%s); }','{ d4((void*)%s); }','{ fn_00adfefc((M*)%s); fn_00ab6ca0((void*)@, 0x10420000, 3); }'):
      x='%s m = (%s)fn_00ab6da8(40, 0x10420000, 3); %s q = (%s)m; %s w = (%s)q; fn_00adf308((M*)%s, "s_mediaListLock"); if (!cas(%s, 0, (u32)%s) && %s) '%(tys[0],tys[0],tys[1],tys[1],tys[2],tys[2],A1,Rg,A2,A3)+(k%A4).replace('@',A4)
      L.append(h+'void f() { if (ld(%s)) return; '%Rg+x+' }')
print(len(L)); random.seed(1); random.shuffle(L); add(a,L[:1500]); run(1500)
