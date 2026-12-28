// Reference for the shape of this function: github.com/momusdigital/fnv_decomp (Havok, hkpIterativeLinearCastAgent)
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
struct Pth { float mn; int n; }; struct In { u32 z[8]; float tol; u32 y[27]; }; struct Il : In { W st; float ex, mx; const Pth* p; };
struct Ms; struct Bo { const void* s; u32 k; const void* m; const void* p; Bo() {} inline const Ms& mo() const { return *(const Ms*)m; } }; struct Cp { W p, n; inline float& ds() { return n.at(3); } static inline void am(W& o, const W& a, const W& b, float f) { o.q = vec_madd(b.q, sp(f), a.q); }  }; struct Pp : Cp { const Bo* a; const Bo* b; };
struct Pc { float ed; Pc() : ed(3.40282e+38f) {} virtual ~Pc() {} virtual void ad(const Pp& p); virtual void rs() { ed = 3.40282e+38f; } }; struct Sc : Pc { hkBool h; Cp c; Sc() { rs(); } virtual void ad(const Pp& p); virtual void rs() { h.m_bool = 0; c.ds() = 3.40282e+38f; ed = 3.40282e+38f; } };
struct HV { V4 q; }; struct Tfq { HV c0, c1, c2, c3; Tfq() {} Tfq(const Tfq& o) { HV* d = &c0; const HV* s = &o.c0; HV x = s[0], y = s[1], z = s[2], w = s[3]; d[0] = x; d[1] = y; d[2] = z; d[3] = w; } }; struct Swq { HV c0, c1, c2, c3, c4; }; struct Ms { Tfq tf; Swq s; HV e; float r, a, b; unsigned char c, d, f; }; static inline float d3(const W& a, const W& b) { return fst(hsum(vec_madd(b.q, a.q, ZERO()))); } struct F2 { void* a[2]; typedef void (*Cpf)(const Bo&, const Bo&, const In&, Pc&); Cpf cp; void* b; u32 z; }; struct Dp { u32 z[104]; unsigned char tb[2048]; F2 f[1]; };
struct Ab { u32 z; void* mg; virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void cp(const Bo& a, const Bo& b, const In& i, Pc& c); inline void cq(const Bo& a, const Bo& b, const In& i, Pc& c) { cp(a, b, i, c); } }; struct Ag : Ab { virtual void lc(const Bo& a, const Bo& b, const Il& i, Pc& c, Pc* s); };
/* after momusdigital/fnv_decomp, hkpIterativeLinearCastAgent::linearCast / staticLinearCast */
static inline F2::Cpf gcp(const Dp* d, int a, int b) { return d->f[d->tb[a * 32 + b]].cp; }
void slc(const Bo& a, const Bo& b, const Il& in, Pc& c, Pc* s) { Sc f; In li = in; li.tol += in.mx; const F2::Cpf cpf = gcp((const Dp*)in.z[0], ((const u32*)a.s)[3], ((const u32*)b.s)[3]); cpf(a, b, li, f); if (!f.h.m_bool) return; Pp h; h.a = &a; h.b = &b; h.n.q = f.c.n.q; h.p.q = f.c.p.q; const float& dd = ((const Sc&)f).c.n.at(3); if (dd < in.tol && s) s->ad(h); const W& pv = in.st; const float d0 = dd; float ep; { const float cl = d3(pv, f.c.n); ep = d0 + cl; if (ep > 0.0f) return; if (cl + in.ex >= 0.0f) return; } if (in.p->mn >= d0) { if (d0 > 0.0f) { if ((d0 - ep) * c.ed < d0) return; } h.ds() = 0.0f; c.ad(h); return; }
{  Sc g; const W& gn = g.c.n; Ms m(*(const Ms*)a.m); Bo n; n.p = &a; n.m = &m; n.s = a.s; n.k = 0xffffffff; float t = d0 / (d0 - ep); const int nn = in.p->n; for (int k = 0; k < nn; k++) { g.rs(); { const V4* c_ = &((const Ms*)a.m)->tf.c3.q; const V4 dl = sp(t); const V4 x = pv.q; m.tf.c3.q = vec_madd(x, dl, *c_); } cpf(n, b, li, g); if (!g.h.m_bool) return; const W& hn = h.n; h.p.q = g.c.p.q; h.n.q = g.c.n.q; h.n.at(3) = t; const float ap = d3(pv, g.c.n); if (ap >= 0.0f) return; const float sd = -ap; const float se = gn.at(3); if (sd * hn.at(3) + se > sd) return; if (in.p->mn >= se) break; t += se / sd; if (c.ed < t) return; } } c.ad(h); }
// as ._Z3slcRK2BoS1_RK2IlR2PcPS5_ 00dd2acc
