import h1; from h1 import *; import fam
x='00b20fdc'; s=F[x][2][1]; s1=F[x][0][1]
V=[('2',s),('2r',s.replace('t->g[i].e[j].a.push2(a, b)','Ar<E>& r = t->g[i].e[j].a; r.push2(a, b)')),
('v',s1.replace('E(int x, int y) : a(x), b(y) {}','E(int x, int y) : a(x), b(y) {} E(const E& o) { a = o.a; b = o.b; }')),
('w',s1.replace('E(int x, int y) : a(x), b(y) {}','E(int x, int y) : a(x), b(y) {} E(const E& o) : a(o.a), b(o.b) {}')),
('u',s1.replace('T* q = d + n; if (q) new (q) T(x);','T* q = d + n; if (q) *q = x;')),
('uv',s1.replace('T* q = d + n; if (q) new (q) T(x);','T* q = d + n; if (q) *q = x;').replace('E(int x, int y) : a(x), b(y) {}','E(int x, int y) : a(x), b(y) {} E& operator=(const E& o) { a = o.a; b = o.b; return *this; }'))]
V+=[(l+'c',t.replace('int i, int j, int a, int b)','int i, int j, const E& e_)').replace('int a, int b)','int a, int b)')) for l,t in V[:0]]
V+=[(l+'L',t.replace('struct E { int a, b;','struct E { int a; long b;')) for l,t in V[2:4]]
flags(['-O3']); go(x,V,20,40)
x='00c6e3b8'
B=W+PLN+PA[len(PLN):]
V=[]
H='#include <altivec.h>\ntypedef vector float V4;\n'
FN='void f(Ar<E>* t, const E& e) { t->push(e); }\n// as ._Z1fP2ArI1EERKS0_ 00c6e3b8\n'
cp='V4 x = p->a, y = p->b, z = p->c, w = p->d; b = y; d = w; c = z; a = x;'
for n,e in (('p','struct E { V4 a, b, c, d; E(const E& o) { const E* p = &o; %s } };'%cp),('q','struct E { V4 a, b, c, d; E(const E& o) { const E* p = &o; E* q = this; %s } };'%cp.replace('b =','q->b =').replace('d =','q->d =').replace('c =','q->c =').replace('a =','q->a =')),
 ('l','struct E { V4 a, b, c, d; E(const E& o) { const float* p = (const float*)&o; float* q = (float*)this; V4 x = vec_ld(0, p), y = vec_ld(16, p), z = vec_ld(32, p), w = vec_ld(48, p); vec_st(y, 16, q); vec_st(w, 48, q); vec_st(z, 32, q); vec_st(x, 0, q); } };'),
 ('m','struct E { V4 a, b, c, d; E(const E& o) { const float* p = (const float*)&o; float* q = (float*)this; V4 x = vec_ld(0, p), y = vec_ld(16, p), z = vec_ld(32, p), w = vec_ld(48, p); vec_st(x, 0, q); vec_st(y, 16, q); vec_st(z, 32, q); vec_st(w, 48, q); } };'),
 ('n','struct E { V4 v[4]; E(const E& o) { V4 x = o.v[0], y = o.v[1], z = o.v[2], w = o.v[3]; v[0] = x; v[1] = y; v[2] = z; v[3] = w; } };'),
 ('a','struct E { V4 v[4]; };'),('s','struct M { V4 a, b, c, d; };\nstruct E { M m; };')):
    V.append((n,B+H+e+FN))
    V.append((n+'A',B.replace('if (q) new (q) T(x);','if (q) *q = x;')+H+e+FN))
go(x,V,20,40)
