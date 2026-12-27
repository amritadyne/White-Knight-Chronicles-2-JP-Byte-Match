exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
IN=stub('int','stub_00a3ca28','Dv*'); D1=stub('void','stub_00a3d0cc','int, int, int')
B3=['u32 r = 2; u32 q = g_0153165c_->m_84(K1); if (q) return r; *o = q; if (!b || !stub_00a3ca28(d)) return r; r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_20(d->m_8, K2, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); } return r;','u32 r = 2; u32 q = g_0153165c_->m_84(K1); if (q == 0) { *o = q; if (b && stub_00a3ca28(d)) { r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_20(d->m_8, K2, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); } } } return r;']
O=[];O4=[];O2=[];O5=[]
W='struct Ws { int a, b, c, d; }; struct Tm { int m_0, m_4, m_8; Ws m_12; void* m_28; int m_32; };\n'+stub('Tm*','stub_00a3e058','')+stub('void','stub_00a3d000','Ws*')+stub('void','stub_00a3de38','Tm*')
E3=['*h = 0; Tm* t = stub_00a3e058(); u32 r = 3; if (t) { if (w) t->m_12 = *w; else stub_00a3d000(&t->m_12); t->m_28 = a; r = g_0153165c_->m_8(&t->m_8, K2, &t->m_28, 3, &t->m_32); if (r) stub_00a3de38(t); else { *h = t; t->m_4 = 1; } } return r;','*h = 0; Tm* t = stub_00a3e058(); if (!t) return 3; if (w) t->m_12 = *w; else stub_00a3d000(&t->m_12); t->m_28 = a; u32 r = g_0153165c_->m_8(&t->m_8, K2, &t->m_28, 3, &t->m_32); if (r) { stub_00a3de38(t); return r; } *h = t; t->m_4 = 1; return r;','*h = 0; u32 r = 3; Tm* t = stub_00a3e058(); if (!t) return r; if (w) t->m_12 = *w; else stub_00a3d000(&t->m_12); t->m_28 = a; r = g_0153165c_->m_8(&t->m_8, K2, &t->m_28, 3, &t->m_32); if (r) { stub_00a3de38(t); return r; } *h = t; t->m_4 = 1; return r;']
E3+=[b.replace('t->m_12 = *w;','{ t->m_12.a = w->a; t->m_12.b = w->b; t->m_12.c = w->c; t->m_12.d = w->d; }') for b in E3]
F2='struct Sa { u8 a[8]; }; struct Fz { int z[2]; u32 (*m_8)(int*, u64, void*, u32, int*); int zz[2]; u32 (*m_20)(int, u64, void*, void*, void*, int*); int y[15]; u32 (*m_84)(u64); }; extern "C" { extern Fz* g_0153165c_; }\nstatic inline u64 cv(const Sa& s) { return *(const u64*)&s; }\nstatic inline u64 cw(Sa s) { return *(u64*)&s; }\n'
F3=F2.replace(', u64',', Sa').replace('(u64)','(Sa)').replace('static inline u64 cv(const Sa& s) { return *(const u64*)&s; }\nstatic inline u64 cw(Sa s) { return *(u64*)&s; }\n','static inline u32 c8(int* i, Sa s, void* a, u32 n, int* o) { return g_0153165c_->m_8(i, s, a, n, o); }\nstatic inline u32 c20(int i, Sa s, void* a, void* b, void* c, int* o) { return g_0153165c_->m_20(i, s, a, b, c, o); }\nstatic inline u32 c84(Sa s) { return g_0153165c_->m_84(s); }\n')
for k in ('*(u64*)&k','cv(k)','cw(k)'):
  for b in B3: O.append((DV+F2+IN+D1,b.replace('K1',k).replace('K2',k)))
  for b in E3: O2.append((F2+W,b.replace('K2',k)))
for k in ('*(volatile u64*)&k','*(u64*)(void*)&k'):
  for b in B3: O4.append((DV+F2+IN+D1,b.replace('K1','k').replace('K2',k)))
  for b in E3: O5.append((F2+W,b.replace('K2',k)))
for b in B3: O.append((DV+F3+IN+D1,b.replace('K1','k').replace('K2','k').replace('g_0153165c_->m_84','c84').replace('g_0153165c_->m_20','c20')))
for b in E3: O2.append((F3+W,b.replace('K2','k').replace('g_0153165c_->m_8','c8')))
go('00a3da6c','Dv* d, Sa k, void* a, void* b, void* c, int* o','P2Dv2SaPvS1_S1_Pi',O,'u32',500)
go('00a3da6c','Dv* d, u64 k, void* a, void* b, void* c, int* o','P2DvyPvS1_S1_Pi',O4,'u32',500)
go('00a3e0ac','Tm** h, Sa k, void* a, const Ws* w','PP2Tm2SaPvPK2Ws',O2,'u32',500)
go('00a3e0ac','Tm** h, u64 k, void* a, const Ws* w','PP2TmyPvPK2Ws',O5,'u32',500)
K='struct Cn { char z[1068]; u32 m_1068; char x[20]; int m_1092; void* m_1096; void* m_1100; char w[136]; void (*m_1240)(void*); int m_1244; };\n'
O=[(K+'struct F1 { int z[22]; u32 (*m_88)(void*, void*); u32 (*m_92)(void*, void*); }; struct F2 { int z[9]; u32 (*m_36)(void*, void*); }; extern "C" { extern F1* g_01531654_; extern F2* g_01531664_; }\n'+stub('u32','stub_00a2e6f8','u32'),b) for b in ('if (c->m_1092 == 2) return stub_00a2e6f8(g_01531664_->m_36(c->m_1100, a)); u32 r = stub_00a2e6f8(g_01531654_->m_88(c->m_1096, a)); if (r) return r; return stub_00a2e6f8(g_01531654_->m_92(c->m_1096, b));','if (c->m_1092 != 2) { u32 r = stub_00a2e6f8(g_01531654_->m_88(c->m_1096, a)); if (r) return r; return stub_00a2e6f8(g_01531654_->m_92(c->m_1096, b)); } return stub_00a2e6f8(g_01531664_->m_36(c->m_1100, a));')]
go('00a2f358','Cn* c, void* a, void* b','P2CnPvS1_',O,'u32')
O=[]
ds=['v.p = c;','v.id = id;','v.x = c->m_1244;']
import itertools
for od in itertools.permutations(ds):
 for z in ('E3 v = { 0 };','E3 v; memset(&v, 0, 12);','E3 v = E3();','E3 v = { 0, 0, 0 };'):
  for f in ('if (c->m_1240) { %s %s c->m_1240(&v); }','if (!c->m_1240) return; %s %s c->m_1240(&v);'):
   for q in ('E3','volatile'):
    O.append((K.replace('void (*m_1240)(void*)','int m_1240')+'struct Fp { void (*f)(void*); }; struct E3 { void* p; u32 id; int x; }; struct F3 { int z[14]; int (*m_56)(void*); int y[4]; void (*m_76)(void*, u16); }; extern "C" { extern F3* g_01531658_; void* memset(void*, int, u32); }\n','if (!c) return; if (c->m_1092 != 2) { if (g_01531658_ && g_01531658_->m_56(c)) g_01531658_->m_76(c, id); return; } c->m_1068 &= ~1; '+(f%(z,' '.join(od))).replace('c->m_1240(&v)','(*(void (**)(void*))&c->m_1240)(&v)' if q=='E3' else '((void (*)(void*))c->m_1240)(&v)')))
go('00a30804','u16 id, Cn* c','tP2Cn',O,'void')
