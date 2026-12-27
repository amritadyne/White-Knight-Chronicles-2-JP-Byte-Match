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
M3='struct M3 { hkV c[3]; float& operator()(int r, int k) { return c[k](r); } }; '
SL='extern "C" int fn_00bc8710(const char*); '
CB=HV+'struct Tf { hkV c[4]; void mul(const Tf& a, const Tf& b) __asm__("fn_00c89860"); }; struct Sh { u32 z[5]; const Sh* m_20; u32 y[6]; Tf m_48; }; struct Cd { const Sh* m_0; u32 m_4; const Tf* m_8; const Cd* m_12; Cd(const Cd* p, const Tf* t) { @{cc} } void ss(const Sh* s, u32 k) { @{ss} } }; '
CC=['m_12 = p; m_8 = t;','m_8 = t; m_12 = p;']; SS_=['m_0 = s; m_4 = k;','m_4 = k; m_0 = s;']
B1=['const Sh* s = b.m_0; Tf t; t.mul(*b.m_8, s->m_48); Cd d(&b, &t); d.ss(s->m_20, 0); ','Tf t; const Sh* s = b.m_0; t.mul(*b.m_8, s->m_48); Cd d(&b, &t); d.ss(s->m_20, 0); ','const Sh* s = b.m_0; Tf t; t.mul(*b.m_8, s->m_48); const Cd* bp = &b; Cd d(bp, &t); d.ss(s->m_20, 0); ']
AP=['m_12->p(','const Ag* g = m_12; ((Ag*)g)->p(','Ag& g = *m_12; g.p(']
F('00dd13cc','._ZN2TA1pERK2CdS2_PvS3_',CB+'struct Ag { '+O_(9)+' virtual void p(const Cd& a, const Cd& b, void* c, void* d); }; struct TA { u32 z[3]; Ag* m_12; void p(const Cd& a, const Cd& b, void* i, void* r); };\nvoid TA::p(const Cd& a, const Cd& b, void* i, void* r) { @{b1} @{ap}d, a, i, r); }',cc=CC,ss=SS_,b1=B1,ap=AP)
F('00dd0cac','._ZN2TA1pERK2CdS2_PvS3_S3_',CB+'struct Ag { '+O_(6)+' virtual void p(const Cd& a, const Cd& b, void* c, void* d, void* e); }; struct TA { u32 z[3]; Ag* m_12; void p(const Cd& b, const Cd& a, void* i, void* r, void* x); };\nvoid TA::p(const Cd& b, const Cd& a, void* i, void* r, void* x) { @{b1} @{ap}d, a, i, r, x); }',cc=CC,ss=SS_,b1=B1,ap=AP)
F('00dd1e58','._ZN2TA1pERK2CdS2_PvR2Co',CB+'struct Co { hkBool m_4; Co() : m_4(false) {} virtual ~Co() {} virtual void a(const Cd& a, const Cd& b); }; struct Fc : Co { Co* m_8; Fc(Co* c) : m_8(c) {} virtual void a(const Cd& a, const Cd& b); }; struct Ag { '+O_(4)+' virtual void p(const Cd& a, const Cd& b, void* c, Co& d); }; struct TA { u32 z[3]; Ag* m_12; void p(const Cd& a, const Cd& b, void* i, Co& r); };\nvoid TA::p(const Cd& a, const Cd& b, void* i, Co& r) { Fc f(&r); @{b1} @{ap}d, a, i, f); }',cc=CC,ss=SS_,b1=B1,ap=AP)
F('00dd1f40','._ZN2TA1pERK2CdS2_PvR2Co',CB+'struct Co { float m_4; Co() : m_4(3.40282e+38f) {} virtual ~Co() {} virtual void a(const Cd& a, const Cd& b); }; struct Fc : Co { Co* m_8; Fc(Co* c) : m_8(c) {} virtual void a(const Cd& a, const Cd& b); }; struct Ag { '+O_(5)+' virtual void p(const Cd& a, const Cd& b, void* c, Co& d); }; struct TA { u32 z[3]; Ag* m_12; void p(const Cd& a, const Cd& b, void* i, Co& r); };\nvoid TA::p(const Cd& a, const Cd& b, void* i, Co& r) { Fc f(&r); @{b1} @{ap}d, a, i, f); }',cc=CC,ss=SS_,b1=B1,ap=AP)
MM='static inline void mc(char* d, const char* s, int n) { fn_00bc8580(d, s, n); } '
F('00c87c1c','._Z1fRK2StPKc',MC+SL+MM+'struct St { char* d; int n; int c; St(char* a, int b, int e) : d(a), n(b), c(e) {} St(const St&); ~St(); int gl() const { return n - 1; } };\nSt f(const St& a, const char* b) { @{b} return St(p, l + m + 1, l + m + 1); }',b=['const int m = fn_00bc8710(b); const int l = a.gl(); char* p = (char*)TM->allocateChunk(l + m + 1, 23); mc(p, a.d, l); mc(p + l, b, m + 1);','const int l = a.gl(); const int m = fn_00bc8710(b); char* p = (char*)TM->allocateChunk(l + m + 1, 23); mc(p, a.d, l); mc(p + l, b, m + 1);','const char* q = b; const int m = fn_00bc8710(q); const int l = a.gl(); char* p = (char*)TM->allocateChunk(l + m + 1, 23); mc(p, a.d, l); mc(p + l, q, m + 1);'])
F('00cf2968','._ZN2PTD0Ev','struct Mp { u32 a[4]; void d() __asm__("fn_00cb8e40"); ~Mp() { d(); } }; struct P8 { u32 a, b; }; struct UT : hkReferencedObject { virtual ~UT() {} virtual void u0();'+DL%22+'}; struct PT : UT { hkReferencedObject* m_8; hkArray<P8> m_12; Mp m_24; Mp m_40; virtual ~PT(); virtual void u0(); };\nPT::~PT() { m_8->removeReference(); }')
F('00d8d750','._ZNK2TS1gEP3hkV',HV+'struct Sh { '+O_(12)+' virtual int n() const; virtual const hkV* v(hkV* o) const; }; struct TS { u32 z[6]; const Sh* m_24; u32 y; hkV m_32; const hkV* g(hkV* o) const; };\nconst hkV* TS::g(hkV* o) const { @{b} return o; }',b=['const hkV* v = m_24->v(o); const int n = m_24->n(); hkV* r = o; for (int i = 0; i < n; i++) { r->q = vec_add(v->q, m_32.q); r++; v++; }','const hkV* v = m_24->v(o); for (int i = 0, n = m_24->n(); i < n; ++i) o[i].q = vec_add(v[i].q, m_32.q);'])
F('00da4b68','._ZN2BA1cEPv','struct Ag { '+O_(8)+' virtual void c(void* d); }; struct En { u32 a, b; Ag* m_8; }; struct BA { virtual ~BA(); u32 z[2]; hkArray<En> m_12; void c(void* d); };\nvoid BA::c(void* d) { @{b} delete this; }',b=['hkArray<En>& a = m_12; En* p = a.m_data; En* e = p + a.m_size; for (; p != e; p++) if (p->m_8) p->m_8->c(d);','hkArray<En>& a = m_12; En* p = a.m_data; En* e = a.m_data + a.m_size; for (; p != e; p++) { Ag* g = p->m_8; if (g) g->c(d); }','hkArray<En>& a = m_12; En* p = a.m_data; En* const e = p + a.m_size; while (p != e) { Ag* g = p->m_8; p++; if (g) g->c(d); }'])
F('00ee0178','._Z1fR2LsRii','struct Bd { u8 z[232]; u8 m_232; }; struct Pr { u32 z; Bd* a; Bd* b; }; struct Cn { u32 z[12]; Pr m_48; }; struct El { Cn* m_0; u32 m_4; float m_8; }; struct Ls { El* d; int n; int c; }; static inline bool fx(const Bd* b) { return @{fx}; }\nvoid f(Ls& l, int& k, int n) { for (int i = l.n - n; i < l.n; i++) { const Pr& p = l.d[i].m_0->m_48; @{c} { El& x = l.d[@{k}]; El& y = l.d[i]; @{s} } } }',fx=['b->m_232 == 5 || b->m_232 == 4','(int)b->m_232 == 5 || (int)b->m_232 == 4'],c=['if (fx(p.a) || fx(p.b))','Bd* const* q = &p.a; if (fx(q[0]) || fx(q[1]))'],k=['k++'],s=['El t = x; x = y; y = t;','const El t = x; x = y; y = t;'])
F('00f05260','._Z1fRK3hkVfR2M3',HV+M3+'\nvoid f(const hkV& p, float m, M3& t) { @{a} @{b} }',a=['t(0, 0) -= m * (p(1) * p(1) + p(2) * p(2)); t(1, 1) -= m * (p(2) * p(2) + p(0) * p(0)); t(2, 2) -= m * (p(0) * p(0) + p(1) * p(1));','float& a = t(0, 0); float& b = t(1, 1); float& c = t(2, 2); a -= m * (p(1) * p(1) + p(2) * p(2)); b -= m * (p(2) * p(2) + p(0) * p(0)); c -= m * (p(0) * p(0) + p(1) * p(1));'],b=['t.c[0](1) += m * p(0) * p(1); t.c[1](0) = t.c[0](1); t.c[1](2) += m * p(1) * p(2); t.c[2](1) = t.c[1](2); t.c[2](0) += m * p(2) * p(0); t.c[0](2) = t.c[2](0);','t.c[1](0) = (t.c[0](1) += m * p(0) * p(1)); t.c[2](1) = (t.c[1](2) += m * p(1) * p(2)); t.c[0](2) = (t.c[2](0) += m * p(2) * p(0));'])
F('00f05340','._Z1fRK3hkVfR2M3',HV+M3+'\nvoid f(const hkV& p, float m, M3& t) { @{a} @{b} }',a=['t(0, 0) += m * (p(1) * p(1) + p(2) * p(2)); t(1, 1) += m * (p(2) * p(2) + p(0) * p(0)); t(2, 2) += m * (p(0) * p(0) + p(1) * p(1));'],b=['t.c[0](1) -= m * p(0) * p(1); t.c[1](0) = t.c[0](1); t.c[1](2) -= m * p(1) * p(2); t.c[2](1) = t.c[1](2); t.c[2](0) -= m * p(2) * p(0); t.c[0](2) = t.c[2](0);','t.c[1](0) = (t.c[0](1) -= m * p(0) * p(1)); t.c[2](1) = (t.c[1](2) -= m * p(1) * p(2)); t.c[0](2) = (t.c[2](0) -= m * p(2) * p(0));'])
if __name__=='__main__':
    for a,sym,body,more,o in D:
        if W and a not in W: continue
        if os.path.exists(S+'/hkok/%s.cpp'%a): continue
        try: go(a,sym,body,dict(O1,**o),T,more,hk=HKV)
        except Exception as e: print(a,'ERR',repr(e)[:200])
