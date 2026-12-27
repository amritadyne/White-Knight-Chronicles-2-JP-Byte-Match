exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
H='typedef long long s64; struct Mk { u16 a, b, c; }; extern "C" { void fn_00a92520(); void fn_00a91634(); }\n'
O=[]
E='(%s << 16) | ((s64)%s << 32) | %s'
B='if ((u32)(n - 6) <= 31) { fn_00a92520(); %s fn_00a91634(); }'
P0='u16 *q1 = &p->b, *q2 = &p->c; '
c=[P0+'s64 m = '+E%('p->b','p->c','p->a')+' | (1LL << n); p->a = m; *q1 = m >> 16; *q2 = m >> 32;',
 P0+'s64 m = '+E%('*q1','*q2','p->a')+'; m |= 1LL << n; p->a = m; *q1 = m >> 16; *q2 = m >> 32;',
 'u16 *q0 = &p->a, *q1 = &p->b, *q2 = &p->c; s64 m = '+E%('*q1','*q2','*q0')+' | (1LL << n); *q0 = m; *q1 = m >> 16; *q2 = m >> 32;',
 P0+'s64 m = '+E%('*q1','*q2','p->a')+' | (1LL << n); p->a = m; p->b = m >> 16; p->c = m >> 32;',
 'u16 *q1 = &p->b; s64 m = (*q1 << 16); u16* q2 = &p->c; m |= ((s64)*q2 << 32) | p->a | (1LL << n); p->a = m; *q1 = m >> 16; *q2 = m >> 32;',
 'u16 *q1 = &p->b; u16* q2 = &p->c; s64 k = 1LL << n; s64 m = '+E%('*q1','*q2','p->a')+' | k; p->a = m; *q1 = m >> 16; *q2 = m >> 32;',
 'u16 *q2 = &p->c; u16* q1 = &p->b; s64 m = '+E%('*q1','*q2','p->a')+' | (1LL << n); p->a = m; *q1 = m >> 16; *q2 = m >> 32;',
 P0+'u64 m = '+E%('*q1','*q2','p->a')+' | (1LL << n); p->a = m; *q1 = m >> 16; *q2 = m >> 32;',
 P0+'u64 m = '+E%('*q1','*q2','p->a')+' | (1ULL << n); p->a = m; *q1 = m >> 16; *q2 = (s64)m >> 32;',
]
for x in c: O.append((H+'typedef unsigned long long u64;\n',B%x))
R='static inline s64 g(const u16& a, const u16& b, const u16& c) { return (b << 16) | ((s64)c << 32) | a; } static inline void s(u16& a, u16& b, u16& c, s64 m) { a = m; b = m >> 16; c = m >> 32; }\n'
O.append((H+R,B%'s(p->a, p->b, p->c, g(p->a, p->b, p->c) | (1LL << n));'))
O.append((H+R,B%'s64 m = g(p->a, p->b, p->c) | (1LL << n); s(p->a, p->b, p->c, m);'))
R2=R.replace('const u16& a, const u16& b, const u16& c','const u16* a, const u16* b, const u16* c').replace('u16& a, u16& b, u16& c','u16* a, u16* b, u16* c').replace('(b <<','(*b <<').replace('(s64)c','(s64)*c').replace('| a;','| *a;').replace('{ a =','{ *a =').replace('; b =','; *b =').replace('; c =','; *c =')
O.append((H+R2,B%'s(&p->a, &p->b, &p->c, g(&p->a, &p->b, &p->c) | (1LL << n));'))
R3='static inline void sb(u16* a, u16* b, u16* c, int n) { s64 m = (*b << 16) | ((s64)*c << 32) | *a | (1LL << n); *a = m; *b = m >> 16; *c = m >> 32; }\n'
O.append((H+R3,B%'sb(&p->a, &p->b, &p->c, n);'))
R4='struct Bf { u16 *a, *b, *c; Bf(Mk* p) : a(&p->a), b(&p->b), c(&p->c) {} s64 g() { return (*b << 16) | ((s64)*c << 32) | *a; } void s(s64 m) { *a = m; *b = m >> 16; *c = m >> 32; } };\n'
O.append((H+R4,B%'Bf b(p); b.s(b.g() | (1LL << n));'))
s=['#include "wkc2.h"\n'+h+'void f(Mk* p, int n) { '+b+' }\n// as ._Z1fP2Mki 00aa6dcc\n' for h,b in O]
s+=[x.replace('void f(Mk* p, int n) {','void f(u32 p_, int n) { Mk* p = (Mk*)p_;').replace('P2Mki','ji') for x in s]
sc,D=bat.score('00aa6dcc',s); print(sc); i=sc.index(min(sc)); print(s[i]); bat.show('00aa6dcc',D[i],1500)
