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
ERR='struct hkOstream : hkReferencedObject { void* m_w; hkOstream(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream() __asm__("fn_00ca29f0"); hkOstream& operator<<(const char* s) __asm__("fn_00ca2abc"); }; struct hkErrStream : hkOstream { hkErrStream(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er { virtual void d0(); virtual void d1(); virtual void d2(); virtual void d3(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er* g_err_01558b94; '
E3='struct Er : hkBaseObject { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; '
FM='struct ND { ND* nx; }; struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM; extern "C" void fn_00c8e590(MM*, int, void*, int); extern "C" void* fn_00c8e418(MM*, int, int); struct MM { char z[36]; int lim; FL f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put((ND*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };\n#define MT ((MM*)TM)\n'
L=[16,32,48,64,96,128,160,192,256,320,512,544,1024,2048,4096,8192]
R1='static inline int row(int n) { '+' '.join('if (n <= %d) return %d;'%(x,i+1) for i,x in enumerate(L))+' __asm__ volatile("tw 31,1,1"); return -1; }'
R2='static inline int row(int n) { '+' else '.join('if (n <= %d) { return %d; }'%(x,i+1) for i,x in enumerate(L))+' else { __asm__ volatile("tw 31,1,1"); return -1; } }'
FN=FM.replace('fn_00c8e418','fn_010574a4')

KN=lambda s: s.replace('fn_00c8e418','fn_010574a4')
RB='struct B0 { virtual ~B0() {} }; struct RO : B0 { u16 size; s16 refs; void rr() const __asm__("fn_00c922e8"); void ar() const __asm__("fn_00c91ca4"); void operator delete(void* p) { TM->deallocateChunk(p, ((RO*)p)->size, @{cl}); } }; template <class T> struct Hk { T* d; int n; int cap; int sz() const { return n; } T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) TM->deallocateChunk(d, (cap & 0x3fffffff) * sizeof(T), 24); } }; '
RB=RB.replace('T& operator[]','int sz() const { return n; } T& operator[]')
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
ERR='struct hkOstream : hkReferencedObject { void* m_w; hkOstream(char* b, int n) __asm__("fn_00c9ace8"); virtual ~hkOstream() __asm__("fn_00ca29f0"); hkOstream& operator<<(const char* s) __asm__("fn_00ca2abc"); }; struct hkErrStream : hkOstream { hkErrStream(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); }; struct Er { virtual void d0(); virtual void d1(); virtual void d2(); virtual void d3(); virtual int message(int t, int id, const char* s, const char* f, int l); }; extern Er* g_err_01558b94; '
E3='struct Er : hkBaseObject { virtual void e0(); virtual int message(int t, int id, const char* s, const char* f, int l); }; '
FM='struct ND { ND* nx; }; struct FL { ND* h; int n; ND* get() { ND* r = h; if (r) { n--; h = r->nx; } return r; } void put(ND* p) { n++; p->nx = h; h = p; } }; struct MM; extern "C" void fn_00c8e590(MM*, int, void*, int); extern "C" void* fn_00c8e418(MM*, int, int); struct MM { char z[36]; int lim; FL f[17]; void rel(void* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k]; q->put((ND*)p); } else fn_00c8e590(this, k, p, s); } void* al(int k, int s) { FL* q = &f[k]; void* p = q->get(); if (p) return p; return fn_00c8e418(this, k, s); } };\n#define MT ((MM*)TM)\n'
L=[16,32,48,64,96,128,160,192,256,320,512,544,1024,2048,4096,8192]
R1='static inline int row(int n) { '+' '.join('if (n <= %d) return %d;'%(x,i+1) for i,x in enumerate(L))+' __asm__ volatile("tw 31,1,1"); return -1; }'
R2='static inline int row(int n) { '+' else '.join('if (n <= %d) { return %d; }'%(x,i+1) for i,x in enumerate(L))+' else { __asm__ volatile("tw 31,1,1"); return -1; } }'
FN=FM.replace('fn_00c8e418','fn_010574a4')

KN=lambda s: s.replace('fn_00c8e418','fn_010574a4')
RB='struct B0 { virtual ~B0() {} }; struct RO : B0 { u16 size; s16 refs; void rr() const __asm__("fn_00c922e8"); void ar() const __asm__("fn_00c91ca4"); void operator delete(void* p) { TM->deallocateChunk(p, ((RO*)p)->size, @{cl}); } }; template <class T> struct Hk { T* d; int n; int cap; int sz() const { return n; } T& operator[](int i) { return d[i]; } ~Hk() { if (cap >= 0) TM->deallocateChunk(d, (cap & 0x3fffffff) * sizeof(T), 24); } }; '

RB2=RB.replace('@{cl}','49')
SG=SE
LN='extern const V4 g_0120e230; extern const V4 g_0120e1d0; static inline V4 isq(V4 l) { const V4 z = {0,0,0,0}; V4 r = vec_rsqrte(l); vector bool int m = vec_cmpeq(z, l); V4 rr = vec_madd(r, r, z); V4 h = vec_madd(r, g_0120e230, z); V4 e = vec_madd(vec_nmsub(l, rr, @{one}), h, r); return vec_sel(e, z, m); } static inline float x0(V4 q) { union { V4 q; float r[4]; } u; u.q = q; return u.r[0]; } static inline V4 dt3(V4 a, V4 b) { const V4 z = {0,0,0,0}; V4 m = vec_madd(a, b, z); V4 s = vec_add(m, vec_sld(m, m, 8)); return vec_add(s, vec_sld(m, m, 4)); } static inline float lq(V4 l_) { const V4 z = {0,0,0,0}; V4 l = dt3(l_, l_); return x0(vec_madd(isq(l), l, z)); } '
ON=['(V4){1.0f,1.0f,1.0f,1.0f}','g_0120e1d0']
LN=LN+'static inline V4 spl(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } '
CR='extern const vector unsigned char pA __asm__("lbl_%s"); extern const vector unsigned char pB __asm__("lbl_%s"); static inline V4 cr(V4 a, V4 b) { const V4 z = {0,0,0,0}; @{cr} } '
CRL=['V4 x0 = vec_perm(a, a, pA), y1 = vec_perm(b, b, pB), x1 = vec_perm(a, a, pB), y0 = vec_perm(b, b, pA); return vec_nmsub(x1, y0, vec_madd(x0, y1, z));','return vec_nmsub(vec_perm(a, a, pB), vec_perm(b, b, pA), vec_madd(vec_perm(a, a, pA), vec_perm(b, b, pB), z));','V4 x0 = vec_perm(a, a, pA), x1 = vec_perm(a, a, pB), y0 = vec_perm(b, b, pA), y1 = vec_perm(b, b, pB); return vec_nmsub(x1, y0, vec_madd(x0, y1, z));','V4 x0 = vec_perm(a, a, pA); V4 y0 = vec_perm(b, b, pB); V4 x1 = vec_perm(a, a, pB); V4 y1 = vec_perm(b, b, pA); V4 p = vec_madd(x0, y0, z); return vec_nmsub(x1, y1, p);']
HW='struct hkW : hkV { void sb(const hkV& a, const hkV& b) { q = vec_sub(a.q, b.q); } void cx(const hkV& a, const hkV& b) { q = cr(a.q, b.q); } float d3(const hkV& a) const { return x0(dt3(q, a.q)); } void nz() { const V4 z = {0,0,0,0}; q = vec_madd(q, vec_splat(isq(dt3(q, q)), 0), z); } }; '
for a,me in (('00dbedf8',0),('00dbf6ec',1)):
  sg='const Bo& a, const Bo& b, const In& i, BC& c'
  bd=SM_+'struct Bo; struct In; struct BC { hkBool m_4; @{rs} @{ct} virtual ~BC() { } virtual void ad(const Bo& a, const Bo& b); }; struct Fc : BC { virtual void ad(const Bo& a, const Bo& b); }; struct Fb : BC { BC& m_8; Fb(BC& c) : m_8(c) {} virtual void ad(const Bo& a, const Bo& b); }; extern "C" void fn_00de82d4(%s); extern "C" void fn_00db44d8(%s); '%(sg,sg)
  bo='{ tl("LtCvxList", "StcheckHull"); { Fc f; fn_00de82d4(a, b, i, f); if (f.m_4.m_bool) { tm("Stchildren"); Fb g(c); fn_00db44d8(b, a, i, g); } } tm("Et"); }'
  if me: F(a,'._ZN2Ag2gpERK2BoS2_RK2InR2BC',bd+'struct Ag { void gp(%s); };\nvoid Ag::gp(%s) '%(sg,sg)+bo,tm=TMO[1:],rs=[''],ct=['BC() : m_4(false) {}','BC() { m_4 = false; }','virtual void rs() { m_4 = false; } BC() { rs(); }'])
  else: F(a,'._Z1fRK2BoS1_RK2InR2BC',bd+'\nvoid f(%s) '%sg+bo,tm=TMO[1:],rs=[''],ct=['BC() : m_4(false) {}','BC() { m_4 = false; }','virtual void rs() { m_4 = false; } BC() { rs(); }'])
FX='''struct Fi { u16 v[4]; u8 m_8, m_9; u16 a : 4; u16 b : 4; u16 c : 8; void fl() { @{fl} } }; struct Pt { V4 m_0; V4 m_16; u32 m_32[4]; void fl() { m_0 = vec_madd(m_16, vec_splat(m_16, 3), m_0); const V4 s = {-0.0f, -0.0f, -0.0f, 0.0f}; m_16 = vec_xor(m_16, s); } }; struct Ou { Pt* m_0; u32 a[3]; Pt m_16[64]; u32 y[8]; V4 m_3104; V4 m_3120; float m_3136; u32 x[7]; Fi m_3168; }; struct Bo; struct In; '''
for a,fn in (('00dae410','00da8d28'),('00daf888','00db3740')):
  F(a,'._ZN2Ag2prERK2BoS2_RK2InR2Ou',HV+FX+'struct Ag { void pr(const Bo& a, const Bo& b, const In& i, Ou& o); void pi(const Bo& a, const Bo& b, const In& i, Ou& o) __asm__("fn_%s"); };\nvoid Ag::pr(const Bo& a, const Bo& b, const In& i, Ou& o) { @{h} pi(b, a, i, o); @{l} if (o.m_3136 != t) { const V4 s = {-0.0f, -0.0f, -0.0f, 0.0f}; o.m_3120 = vec_xor(o.m_3120, s); o.m_3168.fl(); } }'%fn,h=['Pt* p = o.m_0; const float t = o.m_3136;','const float t = o.m_3136; Pt* p = o.m_0;'],l=['for (; p < o.m_0; p++) p->fl();','while (p < o.m_0) { p->fl(); p++; }'],fl=['{ const u16 t = a; a = b; b = t; } const int n = m_8, m = m_9; const int k = n + m - 1; { const u16 t = v[0]; v[0] = v[k]; v[k] = t; } if ((n & m) == 2) { const u16 t = v[1]; v[1] = v[2]; v[2] = t; } m_8 = m; m_9 = n;','{ const u16 t = a; a = b; b = t; } const int k = m_8 + m_9 - 1; { const u16 t = v[0]; v[0] = v[k]; v[k] = t; } { const u8 t = m_8; m_8 = m_9; m_9 = t; } if ((m_8 & m_9) == 2) { const u16 t = v[1]; v[1] = v[2]; v[2] = t; }'])
F('00da56d8','._Z1fRK2CdS1_RK2InP2Mg',HV+SG+'struct Ab { hkV m_0, m_16; void se() { @{se} } }; struct Ar { u32 d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} }; static inline V4 sp(float f) { union { V4 q; float r[4]; } u; u.r[0] = f; return vec_splat(u.q, 0); } struct Bv : hkReferencedObject { Mg* m_8; Ar m_12; Ab m_32 __attribute__((aligned(16))); Bv(Mg* m) : m_8(m) { m_32.se(); } virtual void b0(); void* operator new(__SIZE_TYPE__ n) { Bv* b = (Bv*)TM->allocateChunk(n, 32); b->m_memSizeAndFlags = n; return b; } void operator delete(void*) {} }; struct Bw : Bv { Bw(Mg* m) : Bv(m) {} virtual void b0(); }; struct Sq { u32 z[40]; float m_160; };\nvoid* f(const Cd& a, const Cd& b, const In& i, Mg* m) { if (((const Sq*)@{x}.m_8)->m_160 < ((const Sq*)@{y}.m_8)->m_160) return new Bv(m); return new Bw(m); }',x=['a'],y=['b'],se=['m_16.q = sp(3.40282e+38f); m_0.q = sp(3.40282e+38f);'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
