import j5; from j5 import *
o=dict(F); F.clear()
s=o['00aee648'][0][1]
F['00aee648']=[('0',s.replace('extern "C" void fn_00aee590(T*, Rx*);\n',nt('void','fn_00aee590','T*, Rx*')))]
x='00af37ec'
P='struct St { u32 a, b, c, d; St() : a(0), b(0), c(0), d(0) {} %s };\nstruct T { int z[11]; void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } T(u32 n, u32 k) { fn_00b6c434(this, n, k); } };\nextern "C" { void fn_00aea3a0(void*, St*); void fn_00af35d8(T*, void*, void*); void fn_00b6b9e4(T*); }\n'
Q=' T* t = new T(%s, s.a); fn_00af35d8(t, p, 0); fn_00b6b9e4(t); return t; }'
for i,ct in enumerate((': a(0), b(0), c(0), d(0) {}','{ d = 0; a = 0; b = 0; c = 0; }','{ a = b = c = d = 0; }')):
  for k,(m,b,e) in enumerate((('u32 sz() { return al4(b * 4) + b * 48 + c * 32 + d * 16 + c * 16; }','s.c++; u32 n = s.sz();','n & ~15'),('','s.c++; u32 n = ((s.b * 4 + 15) & ~15) + (s.b * 48 + s.c * 32) + s.d * 16 + s.c * 16;','n & ~15'),('','s.c++; u32 n = s.b * 48 + s.c * 32; n += (s.b * 4 + 15) & ~15; n += s.d * 16; n += s.c * 16;','n & ~15'),('','u32 c = s.c + 1; s.c = c; u32 n = s.b * 48; n += c * 32; n += (s.b * 4 + 15) & ~15; n += s.d * 16; n += c * 16;','n & ~15'))):
    ad(x,'._Z1fPv','extern "C" { extern void fn_00b6c434(void*, u32, u32); }\nstatic inline u32 al4(u32 x) { return (x + 15) & ~15; }\n'+P.replace(': a(0), b(0), c(0), d(0) {}',ct)%m+'T* f(void* p) { St s; fn_00aea3a0(p, &s); '+b+Q%e)
x='00af8410'
H='extern "C" { void fn_00c61e58(void*, const Op&); void fn_00b49c4c(void*, Rx*, void*); }\nstruct I { u16 a, b, c; u16 d; };\nstruct V { u32 p; u8 k, l; char y[42]; };\nstruct Q { char z[38]; u16 m; char y[308]; V v[1]; };\nstruct T { int z[50]; int l[6]; Q* q; };\nstruct M { int z[2]; Rx* o; int y; u32 n; I* i; int x; u32 k; };\n'
for b in ('u32 n = m->n; I* i = m->i; u8 k = m->k; for (u32 j = 0; j < n; j++, i++) { Q* q = t->q; if ((q->m >> (i->a - 1)) & 1) { V* v = &q->v[i->a]; v->k = k; v->l = i->c; fn_00b49c4c(i, m->o, v); } }','int n = m->n; I* i = m->i; u32 k = m->k; for (int j = 0; j != n; j++, i++) { Q* q = t->q; if ((q->m >> (i->a - 1)) & 1) { V* v = &q->v[i->a]; v->k = k; v->l = i->c; fn_00b49c4c(i, m->o, v); } }','u32 n = m->n; I* i = m->i; u32 k = m->k; for (u32 j = 0; j < n; ++j, ++i) { u32 a = i->a; if ((t->q->m >> (a - 1)) & 1) { V& v = t->q->v[a]; v.k = k; v.l = i->c; fn_00b49c4c(i, m->o, &v); } }'):
    ad(x,'._Z1fP1TP1M',H+'void f(T* t, M* m) { fn_00c61e58(t->l, Op(m->o)); '+b+' }')
x='00aed2ac'
H='struct R { u32 k; u32 y; }; struct R2 { char* s; };\nextern "C" { extern void* gv; u32 fn_00af4fd4(void*, u32, void*); }\nstruct E { int z[9]; };\nstruct J { int z; u32* l; };\nstruct T { int z[25]; u32 n; Pn<E> a; };\n'
for i,cl in enumerate(('void rz(u32 m) { if (n != m) { if (p) { fn_00b2e380(p, n * sizeof(T)); n = 0; p = 0; } T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; p = q; } } ','void rz(u32 m) { if (n == m) return; if (p) { fn_00b2e380(p, n * sizeof(T)); n = 0; p = 0; } p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } ')):
  for b in ('t->n = 0; t->a.rz(65536); void* g = gv; for (u32 i = 0; i < c; i++) { for (u32* p = j[i]->l; *p; p++) t->n += fn_00af4fd4(g, *p, &t->a.p[t->n]); }','t->n = 0; t->a.rz(65536); void* g = gv; for (u32 i = 0; i < c; i++) { u32* p = j[i]->l; while (*p) { t->n += fn_00af4fd4(g, *p, &t->a.p[t->n]); ++p; } }','t->n = 0; t->a.rz(65536); void* g = gv; for (u32 i = 0; i < c; i++, j++) { u32* p = (*j)->l; while (*p) { t->n = fn_00af4fd4(g, *p, &t->a.p[t->n]) + t->n; ++p; } }'):
    ad(x,'._Z1fP1TPP1Jj',H+'void f(T* t, J** j, u32 c) { '+b+' }',p=PF.replace('T* p; u32 n; Pn()','T* p; u32 n; '+cl+'Pn()'))
if __name__=='__main__': main()
