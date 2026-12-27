from hj import *
from hk1 import HKV,O1
import threading
T=float(sys.argv[1]); W=sys.argv[2:]
VF=lambda p,n: ' '.join('virtual void %s%d();'%(p,i) for i in range(n))
HV='''struct hkV { V4 q; float& operator()(int i) { return ((float*)&q)[i]; } const float& operator()(int i) const { return ((const float*)&q)[i]; } void zero() { const V4 z = {0,0,0,0}; q = z; } void set(float a, float b, float c, float d) { union { V4 q; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.q; } };
'''
B22='''struct B22 : hkBaseObject { u16 m_mem, m_ref; B22() { m_ref = 1; } virtual ~B22() {} void* operator new(__SIZE_TYPE__ n) { B22* b = static_cast<B22*>(TM->allocateChunk(n, 22)); b->m_mem = (u16)n; return b; } void operator delete(void* p) { TM->deallocateChunk(p, static_cast<B22*>(p)->m_mem, 22); } };
'''
D=[]
def F(a_,sym,body,more=(),**o): D.append((a_,sym,body,list(more),o))



SPL='static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); }\n'
IQ='static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); }'
def O_(n): return VF('o',n)
TF='struct Tf { hkV c[4]; };'
def AR(el,dcl,pb): return dcl+' struct Ar { '+el+'* d; int n; int c; void rs(int k) __asm__("fn_00c86620"); '+el+'& ex() { if (n == (c & 0x3fffffff)) rs(sizeof('+el+')); '+el+'& r = d[n]; n++; return r; } void pb(const '+el+'& v) { if (n == (c & 0x3fffffff)) rs(sizeof('+el+')); '+pb+' } };'
PB=['d[n] = v; n++;','d[n++] = v;']
RL='static inline int ix(const hkArray<void*>& a, void* p) { for (int i = 0; i < a.m_size; i++) { if ((int)a[i] == (int)p) return i; } return -1; } static inline void rm(hkArray<void*>& a, int i) { a.m_size--; a.m_data[i] = a.m_data[a.m_size]; } '
AGH='struct Mg; struct C0 : hkReferencedObject { Mg* m_8; C0(Mg* m) : m_8(m) {} static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, 32)); b->m_memSizeAndFlags = (u16)n; return b; } virtual void a0(); }; struct C1 : C0 { C1(Mg* m) : C0(m) {} virtual void a1(); }; struct Cd { const char* m_0; }; struct A3 { void* d; int n; int c; A3() : d(0), n(0), c(0x80000000) {} };'
SC='struct SC { '+O_(6)+' virtual void ar(int c, const char* n, const void* p, int u, int a); }; extern "C" int fn_00cd9adc(int n); template <class T> static inline void sa(SC* c, const char* nm, const hkArray<T>& a) { if (a.m_capacityAndFlags >= 0) { int s = fn_00cd9adc((a.m_capacityAndFlags & 0x3fffffff) * sizeof(T)); c->ar(3, nm, a.m_data, a.m_size * sizeof(T), s); } }'
AC='struct Ca { char* d; int n; int c; void rr(int n, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (@{q}) { @{r} } } };'
R2=['const int c2 = o * 2; rr(k < c2 ? c2 : k, 1);','const int c2 = 2 * o; rr(k > c2 ? k : c2, 1);']
RM=['const int n = --a.m_size; for (int j = i; j < n; j++) a.m_data[j] = a.m_data[j + 1];','a.m_size--; for (int j = i; j < a.m_size; j++) a.m_data[j] = a.m_data[j + 1];','a.m_size--; for (int j = i; j < a.m_size; ++j) { a[j] = a[j + 1]; }']
BD=HV+'struct Bd { u8 z[416]; hkV m_416; void w(float f) __asm__("fn_00df68f0"); void rr() __asm__("fn_00c922e8"); }; struct SO { u32 z[8]; hkArray<Bd*> m_32; Bd* r(int i); void q(); }; static inline void rc(hkArray<Bd*>& a, int i) { @{m} } static inline float g3(const hkV& v) { @{g} }\n'
G3=['hkV t; t.q = vec_splat(v.q, 3); return t(0);','union { V4 q; float f[4]; } t; t.q = vec_splat(v.q, 3); return t.f[0];']
AAB=HV+TF+' struct Aa { hkV a, b; }; struct Sh { '+O_(8)+' virtual void x(const Tf& t, float r, Aa& o) const; }; struct Ci { u32 z[8]; float m_32; }; struct Wd { u32 z[29]; const Ci* m_116; };'
DL=' void operator delete(void* p) { hkReferencedObject* b = static_cast<hkReferencedObject*>(p); TM->deallocateChunk(p, b->m_memSizeAndFlags, %d); } '
DOT='static inline V4 d3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); return vec_add(vec_add(m, vec_sld(m, m, 8)), vec_sld(m, m, 4)); }'
PRM='typedef __vector unsigned char VB; extern const VB g_0121d2c0, g_0121d2d0;'
UN='union UF { V4 q; float f[4]; }; '
MC='extern "C" void fn_00bc8580(void* d, const void* s, u32 n); '
IQ2='union Iq { V4 q; __vector signed int s; __vector unsigned int k; int i[4]; u32 u[4]; float f[4]; }; '
LN='extern const V4 g_0120e230; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, (V4){1.0f,1.0f,1.0f,1.0f}), h, r); return vec_sel(e, z, m); } static inline V4 d3(V4 a) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, a, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float ln(const hkV& a) { const V4 z = {0,0,0,0}; V4 l = d3(vec_ld(0, (const V4*)&a)); V4 s = vec_madd(isq(l), l, z); union { V4 q; float r[4]; } u; u.q = s; return u.r[0]; } '
NW=' static void* operator new(__SIZE_TYPE__ n) { hkReferencedObject* b = static_cast<hkReferencedObject*>(TM->allocateChunk(n, %d)); b->m_memSizeAndFlags = (u16)n; return b; } '
LX='struct Bd { u8 z[164]; u16 m_164; u8 y[66]; u8 m_232; bool fx() const { if (m_232 == 5) return true; return m_232 == 4; } }; struct Pr { u32 z; Bd* a; Bd* b; }; struct Cn { u32 z[12]; Pr* m_48; }; struct El { Cn* m_0; u32 m_4; float m_8; }; struct Ls { El* d; int n; int c; }; '
CX='struct Ci; struct Co { hkV m_0; }; struct Cx { void c(int s, const Ci& i, Co& o) __asm__("fn_00eff394"); }; struct Ci { u32 z[2]; hkBool m_8; u8 y[7]; hkV m_16; u32 x[4]; hkBool m_48; u8 w[15]; int m_64; u32 q[3]; hkV m_80; u32 v[28]; hkV m_208, m_224; }; '
ND='struct Nd; struct NA { Nd** d; int n; int c; void rs(int k) __asm__("fn_00c86620"); void pb(Nd* v) { if (n == (c & 0x3fffffff)) rs(4); @{pb} } }; struct Nd { u32 m_0[8]; u16 m_32[8]; NA m_48; double m_64; Nd* m_72; const void* m_76; u32 m_80, m_84; void rs() { m_64 = 0; for (int i = 0; i < 8; i++) { m_0[i] = 0; m_32[i] = 0; } } Nd(Nd* p, const void* n, u32 x); };\nNd::Nd(Nd* p, const void* n, u32 x) : m_72(p), m_76(n), m_80(0), m_84(x) { m_48.d = 0; m_48.n = 0; m_48.c = 0x80000000; if (p) p->m_48.pb(this); rs(); }'.replace(' : m_72',' : m_48(), m_72').replace('void rs(int k) __asm__','NA() : d(0), n(0), c(0x80000000) {} void rs(int k) __asm__').replace(' m_48.d = 0; m_48.n = 0; m_48.c = 0x80000000;','')
CI='struct Tf2 { u32 z[1]; hkBool ok(float e) const __asm__("fn_00c894f0"); }; '
SPG=HV+LN+'struct Tf; extern "C" void fn_00c8e19c(hkV& o, const Tf& t, const hkV& v); extern "C" void fn_00c8dfb4(hkV& o, const Tf& t, const hkV& v); struct Bd { u8 z[240]; u32 m_240; const Tf& t() const { return (const Tf&)m_240; } }; struct SA { u32 z[6]; Bd* m_24; Bd* m_28; u32 y[4]; hkV m_48, m_64; float m_80; void s(const hkV& a, const hkV& b); };\nvoid SA::s(const hkV& a, const hkV& b) { @{b} }'
ND=ND.replace("u32 m_0[8]","float m_0[8]")
ND=ND.replace("u32 m_0[8]","float m_0[8]")
DB=['if (!(%s)) return false; return %s;','if (!(%s)) return false; if (!(%s)) return false; return true;','if (%s) if (%s) return true; return false;']
SPG=SPG.replace('static inline float ln(const hkV& a) {','static inline float lq(V4 l_) { const V4 z = {0,0,0,0}; V4 l = d3(l_); V4 s = vec_madd(isq(l), l, z); union { V4 q; float r[4]; } u; u.q = s; return u.r[0]; } static inline float ln(const hkV& a) {')

SMA='struct Sm { void** d; u16 n; u16 c; void rs(int k) __asm__("fn_01056b94"); int ix(void* p) const { for (int i = 0; i < n; i++) if (@{e}) return i; return -1; } void pb(void* p) { if (n == (c & 0x3fff)) rs(4); @{pb} } }; '
ASN='struct Ar { @{el}* d; int n; int c; void operator=(const Ar& o) { const int m = c & 0x3fffffff; if (m < o.n) { if (c >= 0) TM->deallocateChunk(d, m * sizeof(@{el}), 24); d = (@{el}*)TM->allocateChunk(o.n * sizeof(@{el}), 24); c = o.n | (c & 0x40000000); } @{e} } }; '
EE=['const int k = o.n; void** p = d; n = k; void* const* s = o.d; for (int i = 0; i < k; i++) p[i] = s[i];','n = o.n; for (int i = 0; i < n; i++) d[i] = o.d[i];','const int k = o.n; n = k; void** p = d; void* const* s = o.d; for (int i = 0; i < k; i++) p[i] = s[i];']
VB='struct Wc { '+O_(13)+' virtual int n() const; }; struct Vh { u32 z[15]; Wc* m_60; }; struct E80 { u32 z[20]; }; struct E48 { u32 z[12]; }; '
MS=HV+'struct Rt { hkV c[3]; void s(const hkV& q) __asm__("fn_01057334"); }; struct MS { Rt r; hkV m_48, m_64, m_80, m_96, m_112, m_128, m_144; }; static inline void rm(hkV& o, const Rt& r, const hkV& v) { const V4 z = {0,0,0,0}; V4 a = vec_madd(vec_splat(v.q, 0), r.c[0].q, z); a = vec_madd(vec_splat(v.q, 1), r.c[1].q, a); o.q = vec_madd(vec_splat(v.q, 2), r.c[2].q, a); } static inline void cm(MS& o) { hkV c; rm(c, o.r, o.m_128); c.q = vec_add(o.m_48.q, c.q); float t = o.m_64(3); o.m_64 = c; o.m_80 = c; o.m_64(3) = t; o.m_80(3) = 0.0f; }\n'
l="F('00dcc80c',"
MAP='struct Mp { struct E { @{kt} k, v; }; E* d; int n; int m; void rz(int k) __asm__("@{rz}"); int in(@{kt} k, @{kt} v); };\nint Mp::in(@{kt} k, @{kt} v) { if (n * 2 > m) rz(m + m + 2); @{h} int r = 1; @{l} n += r; d[i].k = k; d[i].v = v; return r; }'
HO=dict(h=['int i = ((u32)k >> 4) * 0x9E3779B1 & m;'],l=['while (d[i].k != (@{kt})-1) { if (d[i].k == k) { r = 0; break; } i = (i + 1) & m; }','for (; d[i].k != (@{kt})-1; i = (i + 1) & m) if (d[i].k == k) { r = 0; break; }'])
def sub(s,kt): return s.replace('@{kt}',kt)
RB=HV+TF+DOT+UN+' extern const Tf* g_015571c0; struct Aa { hkV a, b; }; struct Sp { '+O_(8)+' virtual void x(const Tf& t, float r, Aa& o) const; }; static inline float l2(V4 v) { UF u; u.q = d3(v, v); return u.f[0]; } static inline float mx(float a, float b) { return __fsel(a - b, a, b); } struct Mt { '+O_(12)+' virtual void m(); }; struct __attribute__((aligned(16))) RB { u32 z[4]; Sp* m_16; u32 y[51]; Mt m_224; u32 x[35]; hkV m_368; u32 w[4]; float m_400; void g(); };\nvoid RB::g() { m_224.m(); Aa a; m_16->x(*g_015571c0, 0.0f, a); const hkV& c = m_368; @{b} }'
SL='extern "C" int fn_00bc8710(const char*); '
SI='static inline void si(hkV* m) { m[0].zero(); m[1].zero(); m[2].zero(); m[0](0) = 1.0f; m[1](1) = 1.0f; m[2](2) = 1.0f; } '
SD=HV+'struct Tf { hkV c[4]; void mul(const Tf& a, const Tf& b) __asm__("fn_00c89860"); }; struct Sh { u32 z[3]; int m_12; u32 y; const Sh* m_20; u32 x[6]; Tf m_48; }; struct Cd { const Sh* m_0; u32 m_4; const Tf* m_8; const Cd* m_12; Cd(const Cd* p, const Tf* t) { m_12 = p; m_8 = t; } void ss(const Sh* s, u32 k) { m_0 = s; m_4 = k; } }; struct In; typedef void (*Fp)(const Cd& a, const Cd& b, const In& i, void* o); struct Fe { Fp f[5]; }; struct Di { u8 z[416]; u8 m_416[64][32]; Fe m_2464[4]; const Fe& ge(int a, int b) const { return m_2464[m_416[a][b]]; } }; struct In { const Di* m_0; }; '
CG='struct Sh { u32 z[3]; int m_12; const Sh* m_16; }; struct Cd { const Sh* m_0; u32 m_4; const void* m_8; const Cd* m_12; }; struct In; struct Mg; typedef void* (*Fp)(const Cd& a, const Cd& b, const In& i, Mg* m); struct Fe { Fp f[5]; }; struct Di { u8 z[416]; u8 m_416[32][32]; u8 m_1440[32][32]; Fe m_2464[4]; void* ne(const Cd& a, const Cd& b, const In& i, Mg* m) const; }; struct In { const Di* m_0; u32 z[19]; u32 m_80; }; inline void* Di::ne(const Cd& a, const Cd& b, const In& i, Mg* m) const { u8 t; if (i.m_80) t = m_1440[a.m_0->m_12][b.m_0->m_12]; else t = m_416[a.m_0->m_12][b.m_0->m_12]; return m_2464[t].f[0](a, b, i, m); } struct CA : hkReferencedObject { Mg* m_8; CA(Mg* m) : m_8(m) {} virtual ~CA(); }; struct BA : CA { void* m_12; void* m_16; BA(const Cd& a, const Cd& b, const In& i, Mg* m); virtual ~BA(); }; '
TM='static inline u32 tb() { u32 t; __asm__ volatile("mftb %0" : "=r"(t)); return t; } struct Mo { u32 z[4]; char* m_16; u32 y[7]; char* m_48; }; extern __thread Mo* tls_mo __asm__("@{tl}"); struct T3 { const char* s; u32 t; u32 x; const char* n; }; static inline void ts(const char* s) { Mo* m = tls_mo; if (m->m_48 > m->m_16) { T3* e = (T3*)m->m_16; e->s = s; e->t = tb(); m->m_16 = (char*)e + 12; } } '
#extern __thread hkThreadMemory* hkThreadMemory__s_threadMemoryInstance;
##define TM hkThreadMemory__s_threadMemoryInstance
SD=SD.replace('struct Fe { Fp f[5]; };','struct Fe { Fp f[5]; const Fp& operator[](int i) const { return f[i]; } Fp g(int i) const { return f[i]; } };').replace('struct Di {','struct Di { const Fe* gp(int a, int b) const { return &m_2464[m_416[a][b]]; }')
AR3=AR('EnP','','@{pb}').replace('EnP& r = d[n]; n++; return r;','return d[n++];')

CG=CG.replace('u8 t; if (i.m_80) t = m_1440[a.m_0->m_12][b.m_0->m_12]; else t = m_416[a.m_0->m_12][b.m_0->m_12];','const int x = a.m_0->m_12; const int y = b.m_0->m_12; @{t}')
MAI='struct Mp { struct E { @{kt} k, v; }; E* d; int n; int m; void rz(int k) __asm__("@{rz}"); u32 in(@{kt} k, @{kt} v); };\nu32 Mp::in(@{kt} k, @{kt} v) { if (@{c} > m) rz(m + m + 2); int i = m & (((u32)k >> 4) * 0x9E3779B1); @{l} return i; }'
LI=['for (;;) { if (k == d[i].k) break; if (d[i].k == (@{kt})-1) { d[i].k = k; d[i].v = v; n++; break; } i = m & (i + 1); }','while (k != d[i].k) { if (d[i].k == (@{kt})-1) { d[i].k = k; d[i].v = v; n++; break; } i = m & (i + 1); }']
CG=CG.replace('u8 t','int t')
LJ=['for (;;) { if (eq(k, @{x}.k)) break; if (eq(@{x}.k, (@{kt})-1)) { @{x}.k = k; d[i].v = v; n++; break; } i = m & (i + 1); }','while (!eq(k, @{x}.k)) { if (@{x}.k == (@{kt})-1) { @{x}.k = k; d[i].v = v; n++; break; } i = m & (i + 1); }']
MAI=MAI.replace('void rz(','static bool eq(@{kt} a, @{kt} b) { return a == b; } void rz(')

OW='struct Ca { char* d; int n; int c; void rr(int k_, int s) __asm__("fn_00c86700"); void rv(int k) { const int o = c & 0x3fffffff; if (o < k) { const int c2 = o * 2; rr(k < c2 ? c2 : k, 1); } } }; static inline void* ga(int n, int c) { hkThreadMemory* t = TM; void* p = t->allocateChunk(n, c); ((hkReferencedObject*)p)->m_memSizeAndFlags = n; return p; } struct SW : hkReferencedObject { }; struct AW : SW { Ca* m_8; int m_12; int m_16; void* operator new(unsigned long n) { return ga(n, 27); } AW(Ca* a) : m_8(a), m_12(a->n), m_16(1) { @{t} } virtual ~AW(); }; struct Ar0 : hkReferencedObject { }; struct OA : Ar0 { hkReferencedObject* m_8; hkBool m_12; OA(Ca* a, hkBool b); virtual ~OA(); };'
OW=OW.replace('operator new(unsigned long n)','operator new(unsigned int n)')

OW=OW.replace('struct SW : hkReferencedObject { };','struct SW : hkReferencedObject { virtual ~SW(); };') if 0 else OW.replace('hkReferencedObject* m_8; hkBool m_12; OA(Ca* a, hkBool b);','hkReferencedObject* m_8; char m_12; OA(Ca* a, char b);').replace('struct Ar0 : hkReferencedObject { }; struct OA : Ar0','struct OA : hkReferencedObject')
OW=OW.replace('struct SW : hkReferencedObject { }; struct AW : SW','struct AW : hkReferencedObject')
for a in('00c9f69c','00c9fa44'):
    F(a,'._ZN2OAC1EP2Cac',OW+'\nOA::OA(Ca* a, char b) : m_12(b) { @{b} }',t=['m_8->rv(m_8->n + 1); m_8->d[m_8->n] = 0;','a->rv(a->n + 1); m_8->d[m_8->n] = 0;'],b=['Ca* const c = a; m_8 = new AW(c);','hkReferencedObject* r = new AW(a); m_8 = r;','m_8 = new AW(a);'])
F('00f5bb38','._ZNK2AN1gEffP2EViRK2x','struct EV { u16 m_0; float m_4; u32 m_8; }; struct x; struct A2 { float t; u32 n; }; struct Tr { u32 z; A2* d; int n; }; struct AN { u32 z[3]; float m_12; u32 y[3]; Tr** m_28; int m_32; @{rt} g(float t, float dt, EV* o, int n) const; };\n@{rt} AN::g(float t, float dt, EV* o, int n) const { int c = 0; @{z} { const float e = t + dt; float w = -3.40282e+38f; if (e > m_12) w = e - m_12; for (u16 i = 0; i < m_32; i++) { const Tr& r = *m_28[i]; for (int j = 0; j < r.n; j++) { const A2& k = r.d[j]; const float f = k.t; if ((t <= f && e > f) || w > f) { @{s} @{b} } } } } @{l} return c; }',rt=['u32'],q=['return c;'],l=[''],k=['r.d[j]'],b=['c++; if (c == n) return c;','if (++c == n) return c;'],z=['if (n == 0) return 0;','if (n)'],s=['EV& v = o[c]; v.m_0 = i; const A2& q = r.d[j]; v.m_4 = q.t; v.m_8 = q.n;','o[c].m_0 = i; const A2& q = r.d[j]; o[c].m_4 = q.t; o[c].m_8 = q.n;'])
F('00e36e28','._ZN2BL1rEffRKi','extern "C" void fn_00e80cb0(char* c, float a, float b, const void* i); struct Tm { u8 z[3]; u8 n; }; static inline const Tm* ad(const Tm* t, int n) { return (const Tm*)((const char*)t + n); } struct BL { u32 z[21]; u16 m_84, m_86, m_88; u16 x; hkArray<char*> m_92; void r(float a, float b, const int& i); };\nvoid BL::r(float a, float b, const int& i) { @{b} }',b=['for (int k = 0; k < m_92.getSize();) { @{d} c = (u32)m_92[k]; k++; if (m_84 == k) e = c + m_86; else if (m_92.getSize() == k) e = c + m_88; else e = c + 512; @{w} { const Tm* t = (const Tm*)c; fn_00e80cb0((char*)c, a, b, &i); c += t->n; } }'],d=['u32 e, c;','u32 e; u32 c;','int e, c;'],w=['while (c < e)','while (e > c)','for (; e > c;)'])

F('00e3f708','._ZN2WO1rEP2Aci','struct W; struct Ac { u32 z[2]; struct Bw { u32 z[9]; u32 f1 : 8; u32 f0 : 2; u32 f2 : 22; }* m_8; }; extern "C" void fn_00e3b438(Ac* a); struct WO { u32 z[34]; int m_136, m_140, m_144; u32 y; hkBool m_152; u32 x; int m_160; u32 w[37]; void* m_312; void lk() __asm__("fn_00e3ac80"); void p1() __asm__("fn_00e05e24"); void p2() __asm__("fn_00e05df0"); void ck() { if (m_144 == 0 && !m_152) { if (m_136) p1(); if (m_160 == 1 && m_140) p2(); } } void r(Ac* a, int f); void un(Ac* a, int f) { if (f) if (m_312) lk(); } };\nvoid WO::r(Ac* a, int f) { a->m_8->f0 @{o}; if (m_144) { @{a} fn_00e3b438(a); } else { m_144 = 1; @{a} fn_00e3b438(a); m_144--; ck(); } }',a=['if (f) if (m_312) lk();','if (f != 0 && m_312) { lk(); }'],o=['= 1'],z=['if(0)'])
UQ=[]
F('00de5808','._ZNK2CL1gEPKtiP3hkV',HV+'struct Ch { '+O_(13)+' virtual void g(const u16* k, int n, hkV* o) const; }; struct CL { u32 z[17]; Ch** m_68; void g(const u16* k, int n, hkV* o) const; };\nvoid CL::g(const u16* k, int n, hkV* o) const { for (int i = 0; i < n; i++) { const int s = @{s}; u16 l = @{m}; @{c} } }',s=['k[i] >> 8'],m=['k[i] & 0xff','(u8)k[i]'],c=['m_68[s]->g(&l, 1, o); hkV t = *o; hkV u = *o; ((u32*)&u)[3] = (((u32*)&t)[3] & 0x3fffffff) + (s << 8) | 0x3f000000; *o++ = u;','m_68[s]->g(&l, 1, o + i); hkV t = o[i]; hkV u = o[i]; ((u32*)&u)[3] = (((u32*)&t)[3] & 0x3fffffff) + (s << 8) | 0x3f000000; o[i] = u;','hkV& p = o[i]; m_68[s]->g(&l, 1, &p); hkV t = p; hkV u = p; ((u32*)&u)[3] = (((u32*)&t)[3] & 0x3fffffff) + (s << 8) | 0x3f000000; p = u;'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
