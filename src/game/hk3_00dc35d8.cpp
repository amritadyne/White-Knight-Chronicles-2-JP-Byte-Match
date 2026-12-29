// Reference for the shape of this function: github.com/momusdigital/fnv_decomp (Havok, hkpMultiSphereAgent)
#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 27)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 27); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  void pz(const T& t) { if (n == cap()) rm(sizeof(T)); int k = n; d[k] = t; n = k + 1; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };
typedef vector unsigned int U4; typedef vector unsigned char B4; typedef vector int I4;
static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
static inline B4 pa_() { const B4 z = {4,5,6,7,8,9,10,11,0,1,2,3,12,13,14,15}; return z; } static inline B4 pb_() { const B4 z = {8,9,10,11,0,1,2,3,4,5,6,7,12,13,14,15}; return z; } static inline U4 sg_() { const U4 z = {0x80000000,0x80000000,0x80000000,0x80000000}; return z; }
#define pa pa_()
#define pb pb_()
#define sg sg_()
 struct Tb { U4 v[16]; }; extern const Tb mk_;
#define mk mk_.v
 static inline V4 kh_() { const V4 z = {-0.5f,-0.5f,-0.5f,-0.5f}; return z; }
#define kh kh_()
static inline U4 kw_() { const U4 z = {0,0,0,0xffffffff}; return z; }
#define kw kw_()

struct W; union UF { V4 q; float f[4]; int i[4]; };
static inline float fst(V4 e) { UF u; u.q = e; return u.f[0]; }
static inline V4 sp(float f) { UF u; u.f[0] = f; return vec_splat(u.q, 0); }
static inline V4 hsum(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(d, d, 4)); }
struct W { V4 q; W() {} W(const W& o) : q(o.q) {} W& operator=(const W& o) { q = o.q; return *this; }
 inline void setf(float x, float y, float z, float w = 0.0f) { UF u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.i[3] = 0; q = u.q; } inline void zero() { q = ZERO(); } inline void sub(const W& a, const W& b) { q = vec_sub(a.q, b.q); } inline void add(const W& a, const W& b) { q = vec_add(a.q, b.q); }
 inline void mul4(const W& a, const W& b) { q = vec_madd(a.q, b.q, ZERO()); } inline void mul(const W& a, float f) { q = vec_madd(a.q, sp(f), ZERO()); }
 inline void crs(const W& a, const W& b) { const V4 X = vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b.q, b.q, pb), ZERO()); q = vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), X); }
 inline float dot3(const W& b) const { return fst(hsum(vec_madd(q, b.q, ZERO()))); } inline float len2() const { return dot3(*this); } inline float& at(int i) { return ((float*)&q)[i]; } inline const float& at(int i) const { return ((const float*)&q)[i]; }
 inline bool eq3(const W& b, float t) const { const V4 d = vec_andc(vec_sub(q, b.q), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); } };
struct SR { V4 v; SR() {} SR(V4 q) : v(q) {} SR(const SR& o) : v(o.v) {} inline float get() const { return fst(v); } };
static inline V4 one_() { const V4 z = {1.0f,1.0f,1.0f,1.0f}; return z; }
extern const float hf_[4] __asm__("lbl_0120e230"); static inline V4 half_() { return *(const V4*)hf_; }
static inline V4 inv_(V4 d) { const V4 i = vec_re(d); return vec_madd(vec_nmsub(i, d, one_()), i, i); }
static inline V4 hd(const W& a, const W& b) { return hsum(vec_madd(a.q, b.q, ZERO())); }
static inline void muls(W& o, const W& a, V4 k) { o.q = vec_madd(a.q, k, ZERO()); }
static inline V4 isq(V4 l) { const V4 r = vec_rsqrte(l); const V4 rr = vec_madd(r, r, ZERO()); const V4 h = vec_madd(r, half_(), ZERO()); return vec_sel(vec_madd(vec_nmsub(l, rr, one_()), h, r), ZERO(), vec_cmpeq(ZERO(), l)); }
struct M3 { W a, b, c; inline W& col(int i) { return (&a)[i]; } inline const W& col(int i) const { return (&a)[i]; } };
struct Tf4 { W c0, c1, c2, c3; inline W& col(int i) { return (&c0)[i]; } inline const W& col(int i) const { return (&c0)[i]; } };
struct Aa { W a, b; inline void ce(W& r) const { r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); } inline void ha(W& r) const { r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO()); } };
static inline void abs_(W& o, const W& a) { o.q = vec_andc(a.q, (V4)sg); }
static inline void setall(W& o, float f) { o.q = sp(f); }
static inline void tp(W& o, const Tf4& t, const W& v) { V4 r = vec_madd(vec_splat(v.q, 0), t.col(0).q, t.col(3).q); r = vec_madd(vec_splat(v.q, 1), t.col(1).q, r); r = vec_madd(vec_splat(v.q, 2), t.col(2).q, r); o.q = r; }
static inline W zv() { W z; z.zero(); return z; }

struct HV { V4 v; void ng(const HV& a) { v = vec_sub((V4){0.0f, 0.0f, 0.0f, 0.0f}, a.v); } void ng2(const HV& a) { const V4 z = (V4){0.0f, 0.0f, 0.0f, 0.0f}; v = vec_sub(z, a.v); } }; static inline void ng(HV& o, const HV& a) { o.v = vec_sub((V4){0.0f, 0.0f, 0.0f, 0.0f}, a.v); }
struct HTf { HV c0, c1, c2, t; HTf() {} HV& col(int i) { return (&c0)[i]; } const HV& col(int i) const { return (&c0)[i]; } HTf(const HTf& o) { HV* d = &c0; const HV* s = &o.c0; HV x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } };
struct HSw { HV c0, c1, r0, r1, com; };
struct HMs { HTf tf; HSw sw; HV da; float r, ld, ad; u8 a, b, c; };
struct HB { virtual ~HB() {} };
struct HR : HB { virtual ~HR() {} virtual void st(void*, const void*) const; u16 size, count; };
struct HS : HR { u32 user; int type; virtual ~HS() {} };
struct HSr : HS { virtual ~HSr() {} };
struct HCx : HSr { virtual ~HCx() {} };
struct HSp : HCx { float radius; u32 pad[3]; HSp(float r) __asm__("fn_00d93058"); virtual ~HSp() {} } ;
struct HMu : HS { int n; int z[3]; HV s[8]; const HV* gs() const { return s; } const HV& gi(int i) const { return s[i]; } int gn() const { return n; } };
struct Bd { const HS* s; u32 k; const HMs* m; const Bd* p; Bd(const Bd* q, const HMs* o) : m(o), p(q) {} void ss(const HS* a, u32 b) { s = a; k = b; } };
struct Px; struct stub_Pc { virtual void ad(const Px& p) = 0; virtual void rs() { ed = 3.40282e+38f; } float ed; stub_Pc() { rs(); } virtual ~stub_Pc() {} };
struct Pq { hkBool eo; Pq() : eo(false) {} hkBool ge() const { return eo; } virtual void ad(const Bd& a, const Bd& b) = 0; virtual ~Pq() {} };
struct In; struct Li; struct Dp; struct Il;
typedef void (*Fcp)(const Bd& a, const Bd& b, const In& i, stub_Pc& c);
typedef void (*Fpn)(const Bd& a, const Bd& b, const In& i, Pq& c);
typedef void (*Flc)(const Bd& a, const Bd& b, const Li& i, stub_Pc& c, stub_Pc* s);
struct Fn { void* cr; Fpn pn; Fcp cp; Flc lc; u32 z; };
struct Dp { u8 z[416]; u8 t[32][32]; u8 u[32][32]; Fn f[4]; Fpn gpn(int a, int b) const { return f[t[a][b]].pn; } Fcp gcp(int a, int b) const { return f[t[a][b]].cp; } Flc glc(int a, int b) const { return f[t[a][b]].lc; } };
struct In { const Dp* d; float z[7]; float tol; }; struct Iz { const Dp* d; float z[7]; float tol; u32 w[27]; }; struct Li : Iz {  HV path; float mx, len; void* cf; void ip(const Li& o) { path.ng(o.path); } };
static inline void tps(HV& o, const HTf& m, const HV& t, const HV& p) { V4 x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); V4 zz = (V4){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, m.col(0).v, zz); y = vec_madd(y, m.col(1).v, x); z = vec_madd(z, m.col(2).v, y); o.v = vec_add(t.v, z); }
 static inline void sp3(HMs& ms, const HMs& o, const HV& p) { V4 x = vec_splat(p.v, 0), y = vec_splat(p.v, 1), z = vec_splat(p.v, 2); V4 zz = (V4){0.0f, 0.0f, 0.0f, 0.0f}; x = vec_madd(x, ms.tf.col(0).v, zz); y = vec_madd(y, ms.tf.col(1).v, x); z = vec_madd(z, ms.tf.col(2).v, y); ms.tf.t.v = vec_add(o.tf.t.v, z); ms.sw.c0.v = vec_add(o.sw.c0.v, z); ms.sw.c1.v = vec_add(o.sw.c1.v, z); }
struct FPc : stub_Pc { stub_Pc& c; FPc(stub_Pc& o) : c(o) {} virtual void ad(const Px& p); virtual ~FPc() {} };
struct FPn : Pq { Pq& c; FPn(Pq& o) : c(o) {} virtual void ad(const Bd& a, const Bd& b); virtual ~FPn() {} };
struct FL : stub_Pc { HV ph; stub_Pc& c; FL(stub_Pc& o, const HV& p) : ph(p), c(o) {} virtual void ad(const Px& p);  }; template <class T> struct Ar2 { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Ag { virtual ~Ag(); virtual void v2(); virtual void v3(); virtual void pn(const Bd&, const Bd&, const In&, Pq&); virtual void cp(const Bd&, const Bd&, const In&, stub_Pc&); virtual void lc(const Bd&, const Bd&, const Li&, stub_Pc&, stub_Pc*); virtual void pr(const Bd&, const Bd&, const In&, void*); int ref; void* mgr; };
struct Kp { u32 k; Ag* a; };
struct Mg : Ag { Ar2<Kp> ar; void glc(const Bd& a, const Bd& b, const Li& in, stub_Pc& c, stub_Pc* st); inline void mlc(const Bd& a, const Bd& b, const Li& in, stub_Pc& c, stub_Pc* st) { const HMu* s = static_cast<const HMu*>(a.s);  HMs ms(*a.m); HSp sh(0.0f); Ar2<Kp>& ar = this->ar; Kp* e = &ar[0]; Bd n(&a, &ms); for (int i = ar.n - 1; i >= 0; i--) { const HV& p = s->s[i]; tps(ms.tf.t, ms.tf, a.m->tf.t, p); sh.radius = ((const float*)&p)[3]; n.ss(&sh, i); e->a->lc(n, b, in, c, st); } } };
 void Mg::glc(const Bd& a, const Bd& b, const Li& in, stub_Pc& c, stub_Pc* st) { Li i2; i2 = in; const HV& pp = in.path; { i2.path.v = vec_sub((V4){0.0f, 0.0f, 0.0f, 0.0f}, pp.v); } FL f(c, pp); if (st) { FL g(*st, in.path); mlc(b, a, i2, f, &g); } else mlc(b, a, i2, f, 0); }
// as ._ZN2Mg3glcERK2BdS2_RK2LiR7stub_PcPS6_ 00dc35d8
