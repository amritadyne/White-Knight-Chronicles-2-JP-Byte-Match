import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/t2.py').read().split("O=[]\nT=[")[0])
D='''extern "C" { void fn_00aa5d44(u32, const char*, int, const char*, const char*, int); void fn_00a92520(); void fn_00a91634(); }
extern u32 g_0141b690_[1], g_01431570_[1];
struct Bm { char z0[12]; u32 m_12; short m_16, m_18; char m_20, m_21; signed char m_22; char m_23; int m_24; int m_28, m_32, m_36, m_40, m_44, m_48, m_52, m_56, m_60, m_64, m_68; void (*m_72)(int, int); int m_76, m_80, m_84; };
struct Gg { u32 z[2]; u32 m_8; u32 y[6]; Bm* m_36; int m_40; }; extern Gg g_01534a84_;
static Bm* __attribute__((noinline)) stub_00a799c0(int, const char*) { Bm* r; __asm__ volatile ("" : "=r"(r)); return r; }
static int __attribute__((noinline)) stub_00a79c40(int) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static void __attribute__((noinline)) stub_00a7a138(Bm*) { __asm__ volatile ("" : : : "memory"); }
'''
W='if (n && (g_0141b690_[0] & 2)) fn_00aa5d44(g_01431570_[0], "d:/prj/sgx/newsgsys/source/sgx/sgxbmg.c", 108, "sgxBmg%s unknown ID (%d)\\n", n, id);'
G('00a799c0',D,'Bm* f(int id, const char* n)','_Z1fiPKc',['if (id >= 0 && id <= g_01534a84_.m_40 - 1) { Bm* b = &g_01534a84_.m_36[id]; if (b->m_12 & 1) return b; } '+W+' return 0;','if (id < 0 || id > g_01534a84_.m_40 - 1 || !(g_01534a84_.m_36[id].m_12 & 1)) { '+W+' return 0; } return &g_01534a84_.m_36[id];','Bm* b; if (id >= 0 && id <= g_01534a84_.m_40 - 1 && ((b = &g_01534a84_.m_36[id])->m_12 & 1)) return b; '+W+' return 0;'])
G('00a79f8c',D,'void f(int id, int a, int b)','_Z1fiii',['Bm* p = stub_00a799c0(id, "AlignBuf"); int o = 0; if (p) { int s = p->m_28; if (a > 0) { int q = (s + a - 1) / a * a; o = q - s; s = q; } int n = p->m_32 - o; if (b > 0) n = n / b * b; p->m_40 = s; p->m_44 = n; p->m_48 = a; p->m_52 = b; }','int o = 0; Bm* p = stub_00a799c0(id, "AlignBuf"); if (p) { int s = p->m_28; if (a > 0) { int t = s; s = (a + s - 1) / a * a; o = s - t; } int n = p->m_32 - o; if (b > 0) n = n / b * b; p->m_52 = b; p->m_40 = s; p->m_44 = n; p->m_48 = a; }'])
G('00a7a138',D,'void f(Bm* p)','_Z1fP2Bm',['if (p->m_22 > 0) return; if (p->m_72 == 0) return; if (p->m_84 < p->m_64) return; fn_00a92520(); p->m_22++; fn_00a91634(); p->m_72(p->m_80, p->m_76); fn_00a92520(); p->m_22--; fn_00a91634();','if (p->m_22 <= 0 && p->m_72 && p->m_84 >= p->m_64) { fn_00a92520(); p->m_22++; fn_00a91634(); p->m_72(p->m_80, p->m_76); fn_00a92520(); p->m_22--; fn_00a91634(); }'])
G('00a7a204',D,'void f(int id, void (*cb)(int, int), int a, int n, int b)','_Z1fiPFviiEiii',[s+' stub_00a7a138(p); }' for s in ['Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { int m = p->m_44; if (m > n) m = n; if (m < 0) m = 0; fn_00a92520(); p->m_84 = m; p->m_72 = cb; p->m_80 = a; p->m_76 = b; fn_00a91634();','Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { int m = p->m_44 <= n ? p->m_44 : n; if (m < 0) m = 0; fn_00a92520(); p->m_84 = m; p->m_72 = cb; p->m_80 = a; p->m_76 = b; fn_00a91634();','Bm* p = stub_00a799c0(id, "SetLowBufCallback"); if (p) { int m = p->m_44; if (m > n) m = n; m = m < 0 ? 0 : m; fn_00a92520(); p->m_84 = m; p->m_72 = cb; p->m_80 = a; p->m_76 = b; fn_00a91634();']])
O=[]
for c in ['if (n > stub_00a79c40(id)) n = stub_00a79c40(id); if (n < 0) n = 0;','#define MN(a,b) ((a)<(b)?(a):(b))']:
  pass
for c in ['n = CL(n, 0, stub_00a79c40(id));','if ((n < stub_00a79c40(id) ? n : stub_00a79c40(id)) < 0) n = 0; else n = (n < stub_00a79c40(id) ? n : stub_00a79c40(id));','n = MX(MN(n, stub_00a79c40(id)), 0);','n = MX(0, MN(n, stub_00a79c40(id)));','n = MX(MN(stub_00a79c40(id), n), 0);']:
    for l in ['int w = p->m_60 + n; while (w >= p->m_44) w -= p->m_44; p->m_60 = w; p->m_64 -= n;','p->m_60 += n; while (p->m_60 >= p->m_44) p->m_60 -= p->m_44; p->m_64 -= n;','int w = p->m_60 + n; const int s = p->m_44; for (; w >= s; ) w -= s; p->m_60 = w; p->m_64 -= n;']:
        O.append(('Bm* p = stub_00a799c0(id, "DecBuf"); if (p) { '+c+' if (n > 0) { fn_00a92520(); '+l+' fn_00a91634(); } stub_00a7a138(p); return n; } return 0;'))
go('00a7a2f0',[D+'#define MN(a,b) ((a)<(b)?(a):(b))\n#define MX(a,b) ((a)>(b)?(a):(b))\n#define CL(v,l,h) ((v)<(l)?(l):(v)>(h)?(h):(v))\nint f(int id, int n) { '+b+' }\n// as ._Z1fii 00a7a2f0\n' for b in O])
D='struct Nd { u32 z[2]; Nd* m_8; u32 y[2]; void* m_20; };\n'
G('00a7b1a8',D,'void* f(Nd* p)','_Z1fP2Nd',['void* r = 0; if (p) { do { r = p->m_20; if (r) break; p = p->m_8; } while (p); } return r;','void* r = 0; while (p) { r = p->m_20; if (r) break; p = p->m_8; } return r;','void* r = 0; for (; p; p = p->m_8) if ((r = p->m_20) != 0) break; return r;','for (; p; p = p->m_8) if (p->m_20) return p->m_20; return 0;'])
G('00a7b53c','','const char* f(const char* p)','_Z1fPKc',['while (*p && (*p == 32 || *p == 9)) p++; return p;','for (; *p; p++) if (*p != 32 && *p != 9) break; return p;','while (*p == 32 || *p == 9) p++; return p;'])
O=[]
D='struct Bu { u16 z0[2]; u16 m_4, z6; Bu* m_8; Bu* m_12; Bu* m_16; };\n'
for a,b,pt in itertools.product(['Bu** q = &p->m_16; while (*q) q = &(*q)->m_12; *q = c;','Bu** q; for (q = &p->m_16; *q; q = &(*q)->m_12) ; *q = c;'],['do { p2->m_4 += c->m_4; p2 = p2->m_8; } while (p2);','for (Bu* k = p; k; k = k->m_8) k->m_4 += c->m_4;'],['Bu*','u32','int']):
    for o in range(3):
        st=['c->m_12 = 0; '+a+' c->m_8 = p; ',a+' c->m_12 = 0; c->m_8 = p; ',a+' c->m_8 = p; c->m_12 = 0; '][o]
        if pt=='Bu*': O.append(D+'void f(Bu* p, Bu* c) { if (p && c) { '+st+('Bu* p2 = p; ' if 'p2' in b else '')+b+' } }\n// as ._Z1fP2BuS0_ 00a7b654\n')
        else: O.append(D+'void f(%s p_, %s c_) { if (p_ == 0) return; if (c_ == 0) return; Bu* p = (Bu*)p_; Bu* c = (Bu*)c_; '%(pt,pt)+st+('Bu* p2 = p; ' if 'p2' in b else '')+b+' }\n// as ._Z1f%s 00a7b654\n'%('jj' if pt=='u32' else 'ii'))
go('00a7b654',O)
D='extern "C" void fn_00aa5d44(u32, const char*, int, const char*, const char*, int); extern u32 g_0141b690_[1], g_01431570_[1]; struct Gb { u32 z[5]; void** m_20; int m_24; }; extern Gb g_01534ab0_;\n'
W2=W.replace('sgxbmg','sgxbus').replace('Bmg','Bus').replace('108','158')
G('00a7b77c',D,'void* f(int id, const char* n)','_Z1fiPKc',['if (id >= 0 && id <= g_01534ab0_.m_24 - 1) { void* b = g_01534ab0_.m_20[id]; if (b) return b; } '+W2+' return 0;','if (id < 0 || id > g_01534ab0_.m_24 - 1 || g_01534ab0_.m_20[id] == 0) { '+W2+' return 0; } return g_01534ab0_.m_20[id];','void* r = 0; if (id >= 0 && id <= g_01534ab0_.m_24 - 1) r = g_01534ab0_.m_20[id]; if (r == 0) { '+W2+' } return r;'])
