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

UQ=[]
B69=open(S_+'/b69.txt').read() if 'S_' in globals() else open(__import__('os').environ['S']+'/b69.txt').read()
SM_='struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00bdd1b0_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { @{tm} } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } '
TMO=['MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { ((E3*)p)->n = n; ((E3*)p)->t = tb(); s->m_16 = p + 12; }','MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); }','MSt* s = tms; E3* e = (E3*)s->m_16; if ((E3*)s->m_48 > e) { e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); }']
SM_=SM_.replace('tls_00bdd1b0_0','tls_00e36834_0')
HH=['int h = 0; for (int i = 0; s[i] != 0; ++i) h = s[i] + 31 * h;','int h = 0; const char* p = s; int i = 0; while (p[i]) { h = 31 * h + p[i]; i++; }','u32 h = 0; for (int i = 0; s[i]; i++) h = h * 31 + (int)s[i];','int h = 0; for (int i = 0; (&s[i])[0]; i++) h = 31 * h + (&s[i])[0];']
SE=SD.replace('u8 m_416[64][32];','u8 m_416[32][32]; u8 m_1440[32][32];').replace('struct In { const Di* m_0; }','struct Mg; struct In { const Di* m_0; u32 z[19]; u32 m_80; void* cr(const Cd& a, const Cd& b, Mg* m) const; }').replace('typedef void (*Fp)(const Cd& a, const Cd& b, const In& i, void* o);','struct Mg; typedef void* (*Fp)(const Cd& a, const Cd& b, const In& i, Mg* m);')

CV=['hkV* v = @{c}; for (int i = 0; i < 4; i++) { @{A} @{i} }','for (int i = 0; i < 4; i++) { hkV* v = &c[i]; @{A} p += @{n}; }','for (int i = 0; i < 4; i++) { hkV& w = c[i]; hkV* v = &w; @{A} p += @{n}; }','float* q = &c[0](0); hkV* v = (hkV*)q; for (int i = 0; i < 4; i++) { @{A} v++; p += @{n}; }']
QM='typedef __vector unsigned int U4; extern "C" const U4 lbl_0120e530[]; static inline V4 sp(float f) { union { V4 q; float f[4]; } u; u.f[0] = f; return vec_splat(u.q, 0); }\nstatic inline @{rt} le(const V4& a, const V4& b, float f, int k) { const V4 s = {-0.0f,-0.0f,-0.0f,-0.0f}; const V4 d = vec_andc(vec_sub(a, b), s); return vec_all_eq((__vector signed int)vec_or(lbl_0120e530[k], (U4)vec_cmpge(sp(f), d)), vec_splat_s32(-1)); }\n'
CV=['for (int i = 0; i < 4; i++) { hkV* v = &col(i); @{A} p += @{n}; }','for (int i = 0; i < 4; i++) { hkV& v0 = col(i); hkV* v = &v0; @{A} p += @{n}; }','hkV* v = &col(0); for (int i = 0; i < 4; i++) { @{A} @{i} }','hkV* v = &col(0); for (int i = 3; i >= 0; i--) { @{A} @{i} }','float* q = (float*)this; for (int i = 0; i < 4; i++) { hkV* v = (hkV*)q; @{A} q += 4; p += @{n}; }']

FN=['00fdf988','00fdfc90','00fe0b80','00fe06b8','00fe11f0','00fdf7b0']
OR=[(i,FN[i]) for i in (3,4,0,1,2,5)]
for d in('D1','D2'):
    F('00ca6ac0','._ZN1T%sEv'%d,B69)
F('00d170c0','._ZN2RG2fsEP2Rwi','struct TM3 { void fs(void* p) __asm__("fn_00c90708"); }; struct It { u32 a; char* m_4; }; struct Rw { char* m_0; It* m_4; int m_8; u32 y[2]; }; struct RG { void fs(Rw* r, int n); };\n#define T3 ((TM3*)TM)\nvoid RG::fs(Rw* r, int n) { for (int j = 0; j < n; j++) { @{b} } T3->fs(r); }',b=['Rw& w = r[j]; It* t = w.m_4; for (int i = 0; i < w.m_8; i++) T3->fs(t[i].m_4); T3->fs(t); T3->fs(w.m_0);','It* t = r[j].m_4; for (int i = 0; i < r[j].m_8; i++) T3->fs(t[i].m_4); T3->fs(t); T3->fs(r[j].m_0);','Rw* w = &r[j]; It* t = w->m_4; for (int i = 0; i < w->m_8; i++) { T3->fs(t[i].m_4); } T3->fs(t); T3->fs(w->m_0);'])
F('00ddab78','._ZN2CC1aEPKii','struct CC : hkReferencedObject { hkArray<u16> m_8; hkArray<u8> m_20; void a(const int* p, int n); };\nvoid CC::a(const int* p, int n) { @{x} for (int i = 0; i < n; i++) { @{y} } }',x=['m_20.pushBack(n);','m_20.pushBack((u8)n);','const u8 k = n; m_20.pushBack(k);','hkArray<u8>& a = m_20; if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 1); a.m_data[a.m_size] = n; a.m_size++;','hkArray<u8>& a = m_20; if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 1); a.m_data[a.m_size++] = n;'],y=['m_8.pushBack(p[i]);','m_8.pushBack((u16)p[i]);','const int v = p[i]; hkArray<u16>& a = m_8; if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 2); a.m_data[a.m_size++] = v;','const int v = p[i]; hkArray<u16>& a = m_8; if (a.m_size == (a.m_capacityAndFlags & 0x3fffffff)) fn_00c86620(&a, 2); a.m_data[a.m_size] = v; a.m_size++;'])
F('00f29ab8','._ZNK2CF1gEiiR7hkArrayIPvE','struct Ch { u32 z[16]; void* m_64[4]; }; struct Bd { u32 z[6]; Ch* m_24; }; struct Rf { Bd* b; int i; }; struct Gr { int s, n, x; }; struct CF { u32 z[2]; Gr* m_8; u32 y[2]; Rf* m_20; void g(int a, int k, hkArray<void*>& o) const; };\nvoid CF::g(int a, int k, hkArray<void*>& o) const { @{g} for (int i = 0; i < g.n; i++) { const Rf& r = m_20[g.s + i]; @{b} } }',g=['const Gr& g = m_8[a];'],b=['void* c = r.b->m_24[r.i].m_64[k]; if (c) o.pushBack(c);','const Ch& h = r.b->m_24[r.i]; void* const c = h.m_64[k]; if (c != 0) o.pushBack(c);'])
for mg,pt,ds in(('R2JB','JB& jj)',['Jb* j = (Jb*)&jj;','Jb& r = (Jb&)jj; Jb* j = &r;']),('RK2Jb','const Jb& jj)',['Jb* j = (Jb*)&jj;'])):
    F('00e36c38','._Z1fPvS_@@'.replace('@@',mg),SM_+'struct JB { u32 q; }; struct Is { u32 z[6]; void* m_24; u32 y[2]; u32 f0 : 8; u32 f1 : 2; u32 f2 : 22; }; struct En { u32 z[23]; u32 m_92[3]; }; struct Jb { u32 z[3]; Is* m_12; En* m_16; }; struct Ar3 { void* d; int n; u32 c; Ar3() : d(0), n(0), c(0x80000000) {} }; extern "C" void fn_00e70318(Is* i); extern "C" void fn_00e400e0(Is* i, void* a, void* b, Ar3& o); extern "C" int fn_00cb2340(void* q, const Jb* a, const Jb* b, int m);\nint f(void* x, void* q, @{pt} { @{ds} tm("TtSplitIsle"); @{b} tm("Et"); return fn_00cb2340(q, @{p}, 0); }'.replace('@{pt}',pt),tm=TMO,ds=ds,p=['(const Jb*)&jj, (const Jb*)&jj','j, j'],b=['Is* const s = j->m_12; s->f1 = 0; Ar3 a; void* e = j->m_16->m_92; fn_00e70318(s); fn_00e400e0(s, s->m_24, e, a);','Is* const s = j->m_12; En* e = j->m_16; s->f1 = 0; Ar3 a; fn_00e70318(s); fn_00e400e0(s, s->m_24, e->m_92, a);','Is* const s = j->m_12; void* e = j->m_16->m_92; Ar3 a; s->f1 = 0; fn_00e70318(s); fn_00e400e0(s, s->m_24, e, a);'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
