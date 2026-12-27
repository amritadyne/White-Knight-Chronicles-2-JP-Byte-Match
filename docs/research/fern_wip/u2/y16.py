exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
t=open(S+'/u2/y9.py').read(); exec(t[t.index("H='"):t.index("B='if")])
H+='struct Mk { u16 a, b, c; };\n'
C=[]
B='if ((u32)(n - 6) <= 31) { fn_00a92520(); %s fn_00a91634(); }'
Gs={'or1':'((s64)C << 32) | A | (B << 16)','or2':'(s64)A | (B << 16) | ((s64)C << 32)'}
O=[]
# class with array of u16 & union
O.append((H+'struct Ar { u16 w[3]; };\n',B%'Ar* q = (Ar*)p; s64 m = ((s64)q->w[2] << 32) | q->w[0] | (q->w[1] << 16) | (1LL << n); q->w[0] = m; q->w[1] = m >> 16; q->w[2] = m >> 32;'))
for ty in ('u16','volatile u16'):
 O.append((H,B%('%s *q1 = (%s*)&p->b, *q2 = (%s*)&p->c; s64 m = ((s64)*q2 << 32) | p->a | (*q1 << 16) | (1LL << n); p->a = m; *q1 = m >> 16; *q2 = m >> 32;'%(ty,ty,ty))))
O.append((H.replace('struct Mk { u16','struct Mk { volatile u16'),B%'s64 m = ((s64)p->c << 32) | p->a | (p->b << 16) | (1LL << n); p->a = m; p->b = m >> 16; p->c = m >> 32;'))
O.append((H,B%'s64 m = ((s64)p->c << 32) | p->a | (p->b << 16); m |= (1LL << n); p->a = m; p->b = m >> 16; p->c = m >> 32;'))
O.append((H.replace('struct Mk { u16 a, b, c; }','struct Mk { u16 a, b, c; } __attribute__((packed))'),B%'s64 m = ((s64)p->c << 32) | p->a | (p->b << 16) | (1LL << n); p->a = m; p->b = m >> 16; p->c = m >> 32;'))
O.append((H.replace('struct Mk { u16 a, b, c; }','struct Mk { u16 a, b, c; } __attribute__((aligned(8)))'),B%'s64 m = ((s64)p->c << 32) | p->a | (p->b << 16) | (1LL << n); p->a = m; p->b = m >> 16; p->c = m >> 32;'))
s=['#include "wkc2.h"\n'+h+'void f(Mk* p, int n) { '+b+' }\n// as ._Z1fP2Mki 00aa6dcc\n' for h,b in O]
sc,D=bat.score('00aa6dcc',s); print(sc)
for i in (0,1,2,3,5,6): print(i); bat.show('00aa6dcc',D[i],600)
