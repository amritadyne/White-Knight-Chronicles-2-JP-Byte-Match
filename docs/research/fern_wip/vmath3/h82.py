from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
for i,l in enumerate(['__builtin_memset(a->s, 0, 32); fn_00077d04(a->s, b, 32);','char* p = a->s; __builtin_memset(p, 0, 32); fn_00077d04(p, b, 32);','a->n = N(); fn_00077d04(a->n.s, b, 32);','a->n = N2(); fn_00077d04(a->n.s, b, 32);','new (&a->n) N(); fn_00077d04(a->n.s, b, 32);','new (&a->n) M(); fn_00077d04(a->n.s, b, 32);','a->n.a(b);','N z = {{0}}; a->n = z; fn_00077d04(a->n.s, b, 32);']+['for (int i = 0; i < 32; i += %d) { %s } fn_00077d04(a->s, b, 32);'%(k,' '.join(f'a->s[i + {j}] = 0;' for j in range(k))) for k in (2,4,8)]):
  for w in ('if (b) { %s }','if (!b) return; %s'):
    t='struct N { char s[32]; inline void a(const char* b) { __builtin_memset(this, 0, sizeof(*this)); fn_00077d04(s, b, 32); } };\nstruct M { char s[32]; inline M() : s() {} };\nstatic inline N N2() { N n; __builtin_memset(&n, 0, 32); return n; }\nstruct A { char p[28]; union { char s[32]; N n; }; };\n'
    T[str(i)+w[3:5]]=W+'inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\n'+E+'char* fn_00077d04(char*, const char*, int);\n'+t+'void fn_003f5cdc(A* a, const char* b) { '+w%l+' }\n}\n'
sv(0x3f5cdc,T,3)
