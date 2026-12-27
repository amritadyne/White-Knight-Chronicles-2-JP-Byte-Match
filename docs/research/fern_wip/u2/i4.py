exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
IN=stub('int','stub_00a3ca28','Dv*'); D1=stub('void','stub_00a3d0cc','int, int, int')
O=[];O2=[]
W0='struct Tm { int m_0, m_4, m_8; Ws m_12; void* m_28; int m_32; };\n'+stub('Tm*','stub_00a3e058','')+stub('void','stub_00a3d000','Ws*')+stub('void','stub_00a3de38','Tm*')
E='*h = 0; Tm* t = stub_00a3e058(); if (!t) return 3; %s t->m_28 = a; u32 r = g_0153165c_->m_8(&t->m_8, K2, &t->m_28, 3, &t->m_32); if (r) { stub_00a3de38(t); return r; } *h = t; t->m_4 = 1; return r;'
Es=[E%'Ws* q = &t->m_12; if (w) *q = *w; else stub_00a3d000(q);',E%'if (w) cp(&t->m_12, w); else stub_00a3d000(&t->m_12);',E%'if (!w) stub_00a3d000(&t->m_12); else t->m_12 = *w;',E%'Ws& q = t->m_12; if (w) { q.a = w->a; q.b = w->b; q.c = w->c; q.d = w->d; } else stub_00a3d000(&q);']
Es+=[b.replace('if (!t) return 3;','u32 r = 3; if (!t) return r;').replace('u32 r = g','r = g') for b in Es]
F2='struct Sa { u8 a[8]; }; struct Fz { int z[2]; u32 (*m_8)(int*, u64, void*, u32, int*); int zz[2]; u32 (*m_20)(int, u64, void*, void*, void*, int*); int y[15]; u32 (*m_84)(T84); }; extern "C" { extern Fz* g_0153165c_; }\nstatic inline u64 cv(const Sa& s) { return *(const u64*)&s; }\n'
for W1 in ('struct Ws { int a, b, c, d; };','struct Ws { int a[4]; };'):
  cp='static inline void cp(Ws* q, const Ws* w) { *q = *w; }\n'
  for b in Es:
     if 'w->a' in b and '[4]' in W1: b=b.replace('q.a = w->a; q.b = w->b; q.c = w->c; q.d = w->d;','q.a[0] = w->a[0]; q.a[1] = w->a[1]; q.a[2] = w->a[2]; q.a[3] = w->a[3];')
     O2.append((F2.replace('T84','u64')+W1+cp+W0,b.replace('K2','*(u64*)&k')))
B='u32 r = 2; u32 q = g_0153165c_->m_84(k); if (q) return r; *o = q; if (!b || !stub_00a3ca28(d)) return r; r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_20(d->m_8, *(u64*)&k, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); } return r;'
B2='u32 r = 2; if (g_0153165c_->m_84(k) == 0) { *o = 0; if (b && stub_00a3ca28(d)) { if (d->m_12 != 1) r = 50005; else { r = g_0153165c_->m_20(d->m_8, *(u64*)&k, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); } } } return r;'
for b in (B,B2):
 O+=[(DV+F2.replace('T84','Sa')+IN+D1,b),(DV+F2.replace('T84','Sa')+IN+D1,b.replace('*(u64*)&k','cv(k)')),(DV+F2.replace('T84','u64')+IN+D1,b.replace('m_84(k)','m_84(*(u64*)&k)'))]
go('00a3da6c','Dv* d, Sa k, void* a, void* b, void* c, int* o','P2Dv2SaPvS1_S1_Pi',O,'u32',900)
go('00a3e0ac','Tm** h, Sa k, void* a, const Ws* w','PP2Tm2SaPvPK2Ws',O2,'u32',1500)
