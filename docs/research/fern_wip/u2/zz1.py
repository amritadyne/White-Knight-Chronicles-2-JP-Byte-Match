exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Qg { char z[24]; int m_24; int m_28; }; extern "C" { extern int g_015305b8_; extern Qg* g_014313c0_[]; int fn_00a40bac(void*, int); }\n'+stub('u32','stub_00a2e6f8','u32')+stub('u32','stub_00a30170','u32, int, u32, u32, u32, u32')+stub('int','stub_00a40970','void*, int')
O.append((h,'if (g_015305b8_ != 1) return 2; Qg* q = g_014313c0_[0]; if (q->m_24 != 1) return 2000; u32 r = stub_00a2e6f8(fn_00a40bac(&q->m_28, 0)); if (r) return r; r = stub_00a30170(a, b, c, d, e, g); u32 x = stub_00a2e6f8(stub_00a40970(&g_014313c0_[0]->m_28, 0)); if (x) r = x; return r;'))
O.append((h,'u32 r = 2; if (g_015305b8_ == 1) { Qg* q = g_014313c0_[0]; r = 2000; if (q->m_24 == 1) { r = stub_00a2e6f8(fn_00a40bac(&q->m_28, 0)); if (r == 0) { r = stub_00a30170(a, b, c, d, e, g); u32 x = stub_00a2e6f8(stub_00a40970(&g_014313c0_[0]->m_28, 0)); if (x) r = x; } } } return r;'))
A('00a2b944','u32 a, int b, u32 c, u32 d, u32 e, u32 g','jijjjj',O,'u32',900)
O=[]
h='struct Yy { void* m_0; u16 m_4; void* m_8; }; struct Xx { int z[3]; Yy* m_12; }; struct Pp { int z; void* m_4; int m_8; char y[44]; void* m_56; int m_60; char x[56]; Xx* m_120; int m_124; }; struct Ft { int z[15]; int (*m_60)(void*, void*); int y[16]; int (*m_128)(u16); }; extern "C" { extern Ft* g_01531668_[]; void fn_00a3fc2c(void**); }\n'+stub('Pp*','stub_00a492c4','u32')+stub('int','stub_00a52c10','Xx*, u8*, int, int')
B='Pp* p = stub_00a492c4(k); if (p) { Xx* x = p->m_120; if (x) { u8 b = v; p->m_8 = 9; stub_00a52c10(x, &b, 1, 32); Yy* y = x->m_12; if (y) { if (g_01531668_[0]) { if (y->m_8) { p->m_8 = 10; g_01531668_[0]->m_60(y->m_0, y->m_8); y->m_8 = 0; } if (y->m_0) { g_01531668_[0]->m_128(y->m_4); y->m_0 = 0; } } fn_00a3fc2c((void**)&x->m_12); } fn_00a3fc2c((void**)&p->m_120); p->m_124 = 0; } if (p->m_56) fn_00a3fc2c(&p->m_56); p->m_60 = 0; if (p->m_4) fn_00a3fc2c(&p->m_4); } p->m_8 = 1;'
O=[(h,B),(h,B.replace('g_01531668_[0]->m_60','g->m_60').replace('if (g_01531668_[0]) {','Ft* g = g_01531668_[0]; if (g) {'))]
A('00a533d4','u32 k, u8 v','jh',O,'void',900)
O=[]
for rt in ('Pq','Pq*'):
 h='struct Pq { int a, b; %s }; struct En { int m_0; }; struct Tb { int m_0, m_4, m_8; }; extern "C" { extern Pq g_011bcfec_; }\n'%('Pq() {} Pq(const Pq& o) : a(o.a), b(o.b) {}' if rt=='Pq' else '')+stub('En*','stub_00a612f0','Tb*, u32')
 for lp in ('int n = t->m_8; for (int i = 0; i != n; i++) {','for (int i = 0, n = t->m_8; i < n; i++) {'):
  for idf in ('int k = ++t->m_0; if (k == 0) { k = 1; t->m_0 = 1; }','int k = t->m_0 + 1; t->m_0 = k; if (!k) t->m_0 = k = 1;','if (++t->m_0 == 0) t->m_0 = 1; int k = t->m_0;'):
   if rt=='Pq*': b='if (t) { %s En* e = stub_00a612f0(t, i); if (!e->m_0) { %s e->m_0 = k; t->m_4++; o->b = k; o->a = i; return o; } } } *o = g_011bcfec_; return o;'%(lp,idf); O.append((h,b))
A('00a61398','Pq* o, Tb* t','P2PqP2Tb',O,'Pq*',900)
O=[]
h='struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Pl { u32 m_0; int m_4; u32 m_8; int m_12; char* m_16; Nd* m_20; Nd* m_24; };\n'+stub('int','stub_00a40024','void**, u32')
for lp in ('Nd* c = (Nd*)(p + 1); Nd* v = 0; p->m_24 = c; for (int i = 0; i < n; i++) { c->m_0 = v; c->m_4 = 0; if (v) v->m_4 = c; v = c; c = (Nd*)((char*)c + st); }','char* c = (char*)(p + 1); Nd* v = 0; p->m_24 = (Nd*)c; for (int i = 0; i < n; i++) { Nd* q = (Nd*)c; q->m_0 = v; q->m_4 = 0; if (v) v->m_4 = q; v = q; c += st; }','char* c = (char*)(p + 1); p->m_24 = (Nd*)c; for (int i = 0; i < n; i++) { Nd* q = (Nd*)(c + i * st); Nd* v = i ? (Nd*)(c + (i - 1) * st) : 0; q->m_0 = v; q->m_4 = 0; if (v) v->m_4 = q; }'):
 for a4 in ('x','&x'):
  if a4=='x': continue
  O.append((h,'if (!o) return -21; u32 st = sz + 12; u32 tot = st * n + 28; void* x; stub_00a40024(&x, tot); Pl* p = (Pl*)x; if (!p) { *o = p; return -22; } p->m_16 = (char*)p + tot; %s p->m_0 = sz; p->m_4 = 0; p->m_8 = n; *o = p; return 0;'%lp))
A('00a61ba4','Pl** o, u32 sz, u16 n','PP2Pljt',O,'int',900)
O=[]
h='struct Nd { Nd* m_0; Nd* m_4; int m_8; }; struct Pl { u32 m_0; int m_4; u32 m_8; int m_12; char* m_16; Nd* m_20; Nd* m_24; }; struct Hh { Nd* a; int b; }; extern "C" void* fn_00bc80a0(void*, int, u32);\n'
rm='if (*l) { if (n->m_4) n->m_4->m_0 = n->m_0; if (*l == n) *l = n->m_4; else n->m_0->m_4 = n->m_4; }'
ps='n->m_0 = n; n->m_4 = 0; n->m_8 = 0; n->m_4 = p->m_24; if (p->m_24) { n->m_0 = p->m_24->m_0; p->m_24->m_0 = n; } p->m_24 = n;'
IN='static inline void rm(Nd** l, Nd* n) { %s }\nstatic inline void ps(Nd** l, Nd* n) { n->m_4 = *l; if (*l) { n->m_0 = (*l)->m_0; (*l)->m_0 = n; } *l = n; }\nstatic inline void ps2(Nd** l, Nd* n) { n->m_4 = 0; n->m_0 = n; n->m_4 = *l; if (n->m_4) { n->m_0 = n->m_4->m_0; n->m_4->m_0 = n; } *l = n; }\n'%rm
for q in ('p->m_4--; fn_00bc80a0(n, 0, p->m_0 + 12); n->m_4 = 0; n->m_0 = n; n->m_8 = 0; ps(&p->m_24, n);','p->m_4--; fn_00bc80a0(n, 0, p->m_0 + 12); n->m_8 = 0; ps2(&p->m_24, n);'):
 for c in ('Nd* n = k.a; if (p && n && n->m_8 == k.b) {','int b = k.b; Nd* n = k.a; if (p && n && n->m_8 == b) {'):
  O.append((h+IN,c+' rm(&p->m_20, n); '+q+' }'))
A('00a61ec4','Pl* p, Hh k','P2Pl2Hh',O,'void',900)
