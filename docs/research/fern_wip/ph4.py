import ph3
from ph3 import *
F.clear()
a='00ac8128'; L=[]
for v,w in vs[:2]:
  for c in V(h.replace('@V',v)+'static inline void* al2(Al* al, u32 n) { return al->v0(n, 0x10020100, 0, 0); }\nvoid f(T* t, const char* s) { fn_00ab6c68(&t->b4); t->vt = %s; fn_00adf308(&t->m, "media.m_objectLock"); @0 fn_00c5eb48(t); t->magic = 0x6d646961; @3 @1 @2 }'%w,[ini[1],ini[0]],[al[2],al[2].replace('if (t->a)','E* e = t->a; if (e)').replace('memset(t->a','memset(e'),al[2].replace('16, 0x10010102','sizeof(E), 0x10010102').replace('t->a = ','E* e = ').replace('if (t->a)','t->a = e; if (e)').replace('memset(t->a','memset(e')],du3,['__builtin_memset(&t->in, 0, 48);']): L.append(c)
add(a,L)
if __name__=='__main__': run(3000)
