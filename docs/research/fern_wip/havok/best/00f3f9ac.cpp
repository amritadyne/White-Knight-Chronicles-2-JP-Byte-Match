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
extern const V4 oo_ __asm__("lbl_0120e1d0"); static inline V4 one_() { return oo_; }
extern const V4 hh_ __asm__("lbl_0120e230"); static inline V4 half_() { return hh_; }
static inline V4 inv_(V4 d) { const V4 i = vec_re(d); return vec_madd(vec_nmsub(i, d, one_()), i, i); }
static inline V4 hd(const W& a, const W& b) { return hsum(vec_madd(a.q, b.q, ZERO())); }
static inline void muls(W& o, const W& a, V4 k) { o.q = vec_madd(a.q, k, ZERO()); }
static inline V4 isq(V4 l) { const V4 z = ZERO(); const V4 r = vec_rsqrte(l); const V4 rr = vec_madd(r, r, z); const V4 h = vec_madd(r, half_(), z); const V4 e = vec_madd(vec_nmsub(l, rr, one_()), h, r); return vec_sel(e, z, vec_cmpeq(z, l)); }
struct M3 { W a, b, c; inline W& col(int i) { return (&a)[i]; } inline const W& col(int i) const { return (&a)[i]; } };
struct Tf4 { W c0, c1, c2, c3; inline W& col(int i) { return (&c0)[i]; } inline const W& col(int i) const { return (&c0)[i]; } };
struct Aa { W a, b; inline void ce(W& r) const { r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO()); } inline void ha(W& r) const { r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO()); } };
static inline void abs_(W& o, const W& a) { o.q = vec_andc(a.q, (V4)sg); }
static inline void setall(W& o, float f) { o.q = sp(f); }
static inline void tp(W& o, const Tf4& t, const W& v) { V4 r = vec_madd(vec_splat(v.q, 0), t.col(0).q, t.col(3).q); r = vec_madd(vec_splat(v.q, 1), t.col(1).q, r); r = vec_madd(vec_splat(v.q, 2), t.col(2).q, r); o.q = r; }
static inline W zv() { W z; z.zero(); return z; }
static inline V4 h4(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(e, e, 4)); }
static inline V4 hs(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(d, d, 4)); }
static inline float dt(const W& a, const W& b) { return fst(hs(vec_madd(a.q, b.q, ZERO()))); }
static inline float d4(const W& a, const W& b) { return fst(h4(vec_madd(a.q, b.q, ZERO()))); }
static inline float fa(float x) { float r; __asm__("fabs %0,%1" : "=f"(r) : "f"(x)); return r; }
static inline W dff(const W& a, const W& b) { W r; r.sub(a, b); return r; }
struct Gs { u32 z[6]; float m_24; }; extern Gs g __asm__("g_0141e160"); typedef __vector unsigned char VB; typedef __vector signed int VI; typedef __vector unsigned int VU;
struct Sv { char z[240]; Tf4 t; char y[128]; W v; void f(float a, float b); };
extern "C" { void aa_(M3&, const W&, float) __asm__("._00c89710"); void mu_(M3&, const M3&, const M3&) __asm__("._00cc0ab4"); void st_(Sv*, const Tf4&) __asm__("._00df8a40"); }
static inline float ln(const W& v) { const V4 l = hs(vec_madd(v.q, v.q, ZERO())); const V4 i = isq(l); return fst(vec_madd(i, l, ZERO())); } static inline float nml(W& v) { const V4 l = hs(vec_madd(v.q, v.q, ZERO())); const V4 i = isq(l); v.q = vec_madd(v.q, vec_splat(i, 0), ZERO()); return fst(vec_madd(i, l, ZERO())); } static inline void nm(W& v) { v.q = vec_madd(v.q, vec_splat(isq(hs(vec_madd(v.q, v.q, ZERO()))), 0), ZERO()); }
static inline void cpt(Tf4& T, const Tf4& t) { { const W a = t.c0, b = t.c1, c = t.c2, d = t.c3; T.c0 = a; T.col(1) = b; T.col(2) = c; T.col(3) = d; } }
static inline W cr3(const W& a, const W& b) { W r; r.crs(a, b); return r; }
static inline void sm3(M3& o, const M3& a, const M3& b) { mu_(o, a, b); } static inline void cp3(Tf4& T, const M3& s) { T.c0 = s.a; T.c1 = s.col(1); T.c2 = s.col(2); } static inline void cp4(Tf4& T, const M3& s) { const V4 a = s.a.q, b = s.col(1).q, c = s.col(2).q; T.c0.q = a; T.c1.q = b; T.c2.q = c; } static inline void cp5(M3& T, const M3& s) { const V4 a = s.a.q, b = s.col(1).q, c = s.col(2).q; T.a.q = a; T.b.q = b; T.c.q = c; }
static inline void ax_(M3& r, const W& x, float a) { aa_(r, x, a); } static inline M3& aw_(M3& r, const W& x, float a) { aa_(r, x, a); return r; } static inline M3 pm_(const M3& a, const M3& b) { M3 o; mu_(o, a, b); return o; }
struct M4 : M3 { void mu(const M3& a, const M3& b) __asm__("._00cc0ab4"); void mv(const M3& a, const M3& b) { mu_(*this, a, b); } }; static inline void smp(M3& o, const M3& a, const M3& b) { mu_(o, a, b); } static inline void smo(M3& o, const M3& a, const Tf4& b) { mu_(o, a, (const M3&)b); } static inline void sm5(const M3& a, M3& o, const M3& b) { mu_(o, a, b); } static inline void sm6(M3& o, const M3& a, const M3& b) { const M3& c = b; const M3& d = a; mu_(o, d, c); } static inline void sm7(M3& o, const M3 a, const M3& b) { mu_(o, a, b); } static inline void sm8(M3& o, M3& a, const M3& b) { M3& O = o; mu_(O, a, b); }
void Sv::f(float a, float b) { Tf4 T; cpt(T, t); if (ln(v) > a) { W n = v; nm(n); W x; { const V4 b = T.c0.q, a = n.q; const V4 X = vec_madd(vec_perm(a, a, pa), vec_perm(b, b, pb), ZERO()); x.q = vec_nmsub(vec_perm(a, a, pb), vec_perm(b, b, pa), X); } const V4 l_ = hs(vec_madd(x.q, x.q, ZERO())); const V4 i_ = isq(l_); const float s = fst(vec_madd(i_, l_, ZERO())); if (s > 0.01f) { muls(x, x, vec_splat(i_, 0)); M3 r, m; const M3& T3 = (const M3&)T; aa_(r, x, -5.0f * (s * b));  ((M4&)m).mu(r, T3); cp3(T, m); st_(this, T); } } }
// as ._ZN2Sv1fEff 00f3f9ac
