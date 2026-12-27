exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
MEM='extern "C" { void* memset(void*, int, unsigned int); void* memcpy(void*, const void*, unsigned int); }\n'
E=U('00a2e6f8','u32')
# 338e0
h='struct Tq { u32 m_0; u32 m_4; }; struct Rs { int m_0; u32 m_4; }; extern "C" { extern int g_01531688_[]; }\n'+U('00a2f624','u32, int*')+U('00a33634','Tq*, Rs*','int')
O=[]
B='if (!r) return 3; int n = 0; r->m_4 = 25; r->m_0 = 1; '
T='r->m_4 = stub_00a2f624(q->m_4, &n); if (r->m_4) return r->m_4; if (n) stub_00a33634(q, r); return r->m_4;'
for b in ('if (!q) return r->m_4 = 3; if (!q->m_0) return r->m_4 = 29; if (!g_01531688_[0]) return r->m_4 = 22; if (q->m_4) { r->m_4 = stub_00a2f624(q->m_4, &n); if (r->m_4 == 0 && n) stub_00a33634(q, r); } else r->m_4 = 1; return r->m_4;','if (!q) { r->m_4 = 3; return 3; } if (!q->m_0) { r->m_4 = 29; return 29; } if (!g_01531688_[0]) { r->m_4 = 22; return 22; } if (q->m_4) { u32 e = stub_00a2f624(q->m_4, &n); r->m_4 = e; if (e) return e; if (!n) return e; stub_00a33634(q, r); return r->m_4; } r->m_4 = 1; return 1;','if (!q) r->m_4 = 3; else if (!q->m_0) r->m_4 = 29; else if (!g_01531688_[0]) r->m_4 = 22; else if (!q->m_4) r->m_4 = 1; else { r->m_4 = stub_00a2f624(q->m_4, &n); if (r->m_4 == 0 && n) stub_00a33634(q, r); } return r->m_4;'):
 for B1 in (B,B.replace('r->m_4 = 25; r->m_0 = 1;','r->m_0 = 1; r->m_4 = 25;')): O.append((h.replace('static int __attribute__((noinline)) stub_00a33634','static void* __attribute__((noinline)) stub_00a33634').replace('{ int r;','{ void* r;') if 0 else h,B1+b))
A('00a338e0','Tq* q, Rs* r','P2TqP2Rs',O,'u32',900)
# 33aa8
h='struct Cf { int m_0, m_4, m_8; char z[152]; int m_164, a, m_172, b, m_180, c, m_188, d, m_196, m_200; char y[24]; char m_228[120]; int m_348, m_352, m_356, m_360, m_364, m_368, m_372; }; struct Gv { char z[216]; int m_216; }; extern "C" { extern Gv* g_01531668_; }\n'+MEM+U('00a406b4','','u32')
O=[]
for v in ('int','void'):
 hh_=h+(U('00a2a130','void*','int') if v=='int' else stub('void','stub_00a2a130','void*'))
 for od in ('c->m_360 = 0; c->m_164 = 0; c->m_172 = 0; c->m_180 = 0; c->m_188 = 0; c->m_196 = 0; c->m_200 = 0; c->m_352 = 0; c->m_356 = 0; c->m_372 = 8192; c->m_364 = 1; c->m_368 = 8192;','c->m_364 = 1; c->m_368 = 8192; c->m_372 = 8192; c->m_356 = 0; c->m_352 = 0; c->m_200 = 0; c->m_196 = 0; c->m_188 = 0; c->m_180 = 0; c->m_172 = 0; c->m_164 = 0; c->m_360 = 0;'):
  O.append((hh_,'if (!c) return 3; memset(c, 0, 376); c->m_4 = 256; c->m_8 = 0; if (g_01531668_) c->m_348 = g_01531668_->m_216 + 1; else c->m_348 = stub_00a406b4() %% 1000 + 6000; %s stub_00a2a130(c->m_228); c->m_0 = 1; return 0;'%od))
A('00a33aa8','Cf* c','P2Cf',O,'u32',900)
# 341d0
h='struct Nd { char z[32]; int m_32; }; struct Cx { Nd* m_0[256]; char z[76]; u32 m_1100; }; struct Gp { char z[12]; int m_12[2]; int m_20; }; struct Gw { int z[2]; int (*m_8)(u32, u16, void*, void*); }; extern "C" { extern Gw* g_01531664_; extern char* g_014313c0_; }\n'+stub('void','stub_00a34114','int, Cx*, u16, void*, void*')+U('00a2fe9c','','int')
O=[]
for b in ('Gw* g = g_01531664_; if (!g) return; if (g->m_8(c->m_1100, id, g_014313c0_ + 12, g_014313c0_ + 20)) return; if (on) { Nd* n = c->m_0[(u16)id]; if (!n) return; if (!n->m_32) return; } stub_00a34114(stub_00a2fe9c(), c, id, a, b);','Gw* g = g_01531664_; if (!g) return; if (g->m_8(c->m_1100, id, g_014313c0_ + 12, g_014313c0_ + 20)) return; if (on) { Nd* n = c->m_0[(u16)id]; if (!n) return; if (!n->m_32) return; stub_00a34114(stub_00a2fe9c(), c, id, a, b); } else stub_00a34114(stub_00a2fe9c(), c, id, a, b);'):
  O.append((h,b))
for t in ('u32','int'): A('00a341d0','%s id, void* a, void* b, int on, Cx* c'%t,'%sPvS_iP2Cx'%t[0].replace('u','j'),O,'void',900)
# 2cec4
h='struct Gp { char z[24]; int m_24; char y[4]; char m_28[4216]; }; extern "C" { extern u32 g_015305b8_[]; extern Gp* g_014313c0_; }\n'+MEM+E+U('00a32a04','')+U('00a329c8','')+U('00a35344','','int')
O=[]
for v in ('int','void'):
 hh_=h+(U('00a2dc64','','int') if v=='int' else stub('void','stub_00a2dc64',''))+X('u32','00a40cb0','void*')+U('00a40cb0','void*')
 for b in ('u32 n = g_015305b8_[1]; if (n == 0) return 2; if (n > 1) { g_015305b8_[1] = n - 1; return 0; } u32 r = stub_00a2e6f8(stub_00a32a04()); if (r) return r; int k = stub_00a35344(); u32 e = stub_00a2e6f8(stub_00a329c8()); if (e) return e; if (k == 0) { e = stub_00a2e6f8(stub_00a40cb0(g_014313c0_->m_28)); if (e) return e; g_014313c0_->m_24 = 0; g_015305b8_[1] = 0; g_015305b8_[0] = 0; } stub_00a2dc64(); memset(g_014313c0_, 0, 4244); return k;','u32 n = g_015305b8_[1]; if (n == 0) return 2; if (n > 1) { g_015305b8_[1] = n - 1; return 0; } u32 r = stub_00a2e6f8(stub_00a32a04()); if (r) return r; int k = stub_00a35344(); u32 e = stub_00a2e6f8(stub_00a329c8()); if (e) return e; if (k == 0) { u32 e2 = stub_00a2e6f8(stub_00a40cb0(g_014313c0_->m_28)); if (e2) return e2; g_014313c0_->m_24 = r; g_015305b8_[1] = r; g_015305b8_[0] = r; } stub_00a2dc64(); memset(g_014313c0_, 0, 4244); return k;'):
  O.append((hh_,b)); O.append((hh_,b.replace('stub_00a40cb0','fn_00a40cb0')))
A('00a2cec4','','v',O,'u32',900)
