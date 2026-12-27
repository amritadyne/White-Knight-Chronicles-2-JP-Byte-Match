exec(open(__import__('os').environ['S']+'/u2/f00.py').read())
IN=stub('int','stub_00a3ca28','Dv*'); D1=stub('void','stub_00a3d0cc','int, int, int')
O=[];O2=[]
W='struct Ws { int a, b, c, d; }; struct Tm { int m_0, m_4, m_8; Ws m_12; void* m_28; int m_32; };\n'+stub('Tm*','stub_00a3e058','')+stub('void','stub_00a3d000','Ws*')+stub('void','stub_00a3de38','Tm*')
B='u32 r = 2; u32 q = g_0153165c_->m_84(k); if (q) return r; *o = q; if (!b || !stub_00a3ca28(d)) return r; r = 50005; if (d->m_12 == 1) { r = g_0153165c_->m_20(d->m_8, k, a, b, c, o); if (r == 0) stub_00a3d0cc(*o, 0, 28); } return r;'
E='*h = 0; Tm* t = stub_00a3e058(); u32 r = 3; if (t) { if (w) t->m_12 = *w; else stub_00a3d000(&t->m_12); t->m_28 = a; r = g_0153165c_->m_8(&t->m_8, k, &t->m_28, 3, &t->m_32); if (r) stub_00a3de38(t); else { *h = t; t->m_4 = 1; } } return r;'
sds=['union Sa { u8 a[8]; u64 v; };','struct Sa { u8 a[8]; } __attribute__((aligned(8)));','struct Sa { union { u8 a[8]; u64 v; }; };','struct Sa { u64 v; Sa(const Sa&); };','struct Sa { union { u8 a[8]; u32 v[2]; }; };','struct Sa { u32 a[2]; };','struct Sa { u16 a[4]; };','struct Sa { u32 a : 16; u32 b : 16; u32 c; };','union Sa { u32 a[2]; u64 v; };','struct Sa { char a[4]; u16 b; u16 c; };','struct Sa { u64 a[1]; };','struct Sa { u64 a : 32; u64 b : 32; };','union Sa { u64 v; struct { u32 a, b; } s; };','struct Sa { u64 v : 64; };','struct Sa { u64 a : 48; u64 b : 16; };']
for sd in sds:
 F2=sd+'struct Fz { int z[2]; u32 (*m_8)(int*, Sa, void*, u32, int*); int zz[2]; u32 (*m_20)(int, Sa, void*, void*, void*, int*); int y[15]; u32 (*m_84)(Sa); }; extern "C" { extern Fz* g_0153165c_; }\n'
 O.append((DV+F2+IN+D1,B)); O2.append((F2+W,E))
go('00a3da6c','Dv* d, Sa k, void* a, void* b, void* c, int* o','P2Dv2SaPvS1_S1_Pi',O,'u32',900)
go('00a3e0ac','Tm** h, Sa k, void* a, const Ws* w','PP2Tm2SaPvPK2Ws',O2,'u32',900)
