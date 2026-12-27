import os,re,itertools
S=os.environ['S']
t=open(S+'/u2/h6.py').read(); exec(t[:t.index("H='''typedef long")])
H='extern int g_0141c3d0_[]; extern u32 g_014324a8_[]; extern "C" { int fn_00ab5c10(u32, const char*, int, const char*, ...); int fn_00ab45b8(const char*, int); void fn_00ab4d50(int, long long, int); int fn_00ab4800(int, void*, int); void fn_00ab2c48(int); void fn_00aaa25c(void*); }\n'+stub('int','stub_00ab64d0','const char*')+stub('int','stub_00ab63f8','const char*, void*')
B='int h = fn_00ab45b8(n, 21); if (h >= 0) { fn_00ab4d50(h, 0, 2); r = fn_00ab4800(h, b, z); fn_00ab2c48(h); } else if (g_0141c3d0_[0] & 1) fn_00ab5c10(g_014324a8_[0], "d:/prj/sgx/newsgsys/source/sgsfile/fileutil.c", 173, "failed to open file (%s,%d)\\n", n, h); return r;'
E('00ab6260','const char* n, void* b, int z','PKcPvi',['int r = -1; '+B, B.replace('int h','int r = -1, h')],'int')
C='int t; if (!z) z = &t; *z = stub_00ab64d0(n); if (*z < 0) return 0; void* b = al(*z); if (b) { int r = stub_00ab63f8(n, b); if (*z != r) { *z = r; fn_00aaa25c(b); b = 0; } } return b;'
E('00ab667c','void* (*al)(u32), const char* n, int* z','PFPvjEPKcPi',[C,C.replace('if (*z < 0) return 0; void* b = al(*z); if (b) {','void* b = 0; if (*z >= 0 && (b = al(*z)) != 0) {'),C.replace('if (b) {','if (!b) return 0; {').replace('*z = r; fn_00aaa25c(b); b = 0;','*z = r; fn_00aaa25c(b); return 0;')],'void*')
D=C.replace('al(*z)','al(*z + 1)').replace('void* b = al','char* b = (char*)al').replace('b = 0; }','b = 0; } else b[r] = 0;')
E('00ab6520','void* (*al)(u32), const char* n, int* z','PFPvjEPKcPi',[D,D.replace('b[r] = 0','b[*z] = 0'),D.replace('if (b) {','if (!b) return 0; {').replace('fn_00aaa25c(b); b = 0; } else','fn_00aaa25c(b); return 0; }'),D.replace('if (b) {','if (!b) return 0; {').replace('fn_00aaa25c(b); b = 0; } else b[r]','fn_00aaa25c(b); return 0; } b[*z]')],'char*')
H='struct Pm { u32 z; u64* m_4; u64* m_8; u32 z2; const char* m_16; }; extern "C" const char* fn_00ab556c(const char*, char*, const char*, const char*);\n'+stub('u32','stub_00ab6a40','const char*')
E('00ab6b0c','void* a, void* q, Pm* p','PvS_P2Pm',[x%(y) for x in ['char b[256]; const char* s = fn_00ab556c(p->m_16, b, ",", " \\t"); *p->m_4 = stub_00ab6a40(b); fn_00ab556c(s, b, ",", " \\t"); *p->m_8 = stub_00ab6a40(b); %s'] for y in ['if (*p->m_4 == 0 || *p->m_8 == 0) return -1; return 0;','return *p->m_4 == 0 || *p->m_8 == 0 ? -1 : 0;','int r = 0; if (*p->m_4 == 0 || *p->m_8 == 0) r = -1; return r;']],'int')
H='''typedef long long s64; struct Cc { u32 v; char z[216]; u32 m_220; }; struct Rg { char z[8]; void* m_8; char y[36]; s64 m_48; s64 q; s64 m_64; }; struct Ot { void* m_0; s64 m_8; int m_16, m_20, m_24; };
static inline const s64& mn(const s64& a, const s64& b) { return a < b ? a : b; }
static inline const s64& mn2(const s64& a, const s64& b) { return b < a ? b : a; }
'''
O=[]
for mm in ('mn(A, B)','mn(B, A)','mn2(A, B)','mn2(B, A)'):
    for z in ('o->m_24 = o->m_20 = o->m_16 = 0;','o->m_16 = 0; o->m_20 = 0; o->m_24 = 0;'):
        for bb in ('(u32)(c->m_220 - o->m_16)','c->m_220 - o->m_16'):
            O.append('o->m_0 = r->m_8; o->m_8 = 0; %s o->m_8 = (s64)c->m_220 * (int)(r->m_48 / c->m_220 + i); if (i == 0) o->m_16 = r->m_48 %% c->m_220; o->m_20 = %s;'%(z,mm.replace('A','r->m_48 + r->m_64 - (o->m_8 + o->m_16)').replace('B',bb)))
E('00ab6f58','Cc* c, Rg* r, int i, Ot* o','P2CcP2RgiP2Ot',O)
H='''typedef long long s64; struct Bk { s64 m_0, m_8, m_16, m_24, m_32; s64 m_40, m_48; }; struct Cd { virtual void a0(); virtual void a1(); virtual void a2(); virtual void a3(); virtual void a4(); virtual void a5(); virtual void a6(); virtual void a7(); virtual void a8(); virtual void a9(); virtual void a10(); virtual void a11(); virtual void a12(); virtual void a13(int, const char*); char z[148]; char m_152[72]; int m_224; Bk* m_228; }; struct Ky { const char* m_0; s64 m_8; };
#define LK(x) __builtin_expect(!!(x), 1)
extern "C" { void _Z10f_00acefb0PyPKc(s64*, const char*); s64 _Z10f_00ade780v(); void _Z10f_00adeb80P10T_00adeb80(void*); void _Z10f_00adead4P10T_00adead4(void*); }
struct D16 { s64 a, b; D16() : a(0), b(0) {} bool operator==(const D16& o) const { return a == o.a && b == o.b; } };
'''
O=[]
for c1 in ('if (LK(k->m_0)) { if (e->m_40 != h[0] || e->m_48 != h[1]) continue; } else if (e->m_40 != 0) continue;','if (LK(k->m_0 != 0) ? (e->m_40 != h[0] || e->m_48 != h[1]) : e->m_40 != 0) continue;'):
    O.append('s64 h[2] = {0, 0}; if (k->m_0) _Z10f_00acefb0PyPKc(h, k->m_0); for (int i = 0; i < c->m_224; i++) { Bk* e = &c->m_228[i]; if (e->m_0 == 2 || e->m_24 != k->m_8) continue; %s if (e->m_0 == 3) return -2; e->m_0 = _Z10f_00ade780v(); return i; } return -1;'%c1)
E('00ab72c0','Cd* c, Ky* k','P2CdP2Ky',O,'int')
E('00ab88c0','Cd* c','P2Cd',['_Z10f_00adeb80P10T_00adeb80(c->m_152); for (int i = 0; i < c->m_224; i++) { s64 s = c->m_228[i].m_0; if (s != 2 && s != 3) c->a13(i, "cache-flush"); } _Z10f_00adead4P10T_00adead4(c->m_152);'])
H='struct Rq { char z[20]; u32 m_20, m_24; }; struct Rm { char z[220]; u32 m_220; char y[48]; char* m_272; }; struct Ap { u32 a[4]; void (*m_16)(void*, void*, u32); }; extern Ap g_0141c5d8_; extern "C" void fn_00bc8580(void*, const void*, u32); struct Hh { u32 h; };\n#define LK(x) __builtin_expect(!!(x), 1)\n'
E('00ab776c','Rm* c, Hh h, int i, void* s, Rq* r','P2Rm2HhiPvP2Rq',['char* d = c->m_272 + i * c->m_220; if (LK(r->m_20 >= 4096)) g_0141c5d8_.m_16(d, s, r->m_20); else fn_00bc8580(d, s, r->m_20); r->m_24 = r->m_20; return true;'],'bool')
