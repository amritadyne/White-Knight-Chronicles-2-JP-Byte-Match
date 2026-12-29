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
struct Cl; struct Mo { V4 z[1]; V4 m_0; V4 y[12]; V4 m_208; V4 m_224; }; struct Bd { u32 z[56]; V4 m_224; V4 z2[12]; V4 m_432; V4 m_448; u8 zz[52]; u16 m_516; }; struct Cp { W p, n; }; struct Co { u32 z[4]; void* m_16; }; struct Rm;
static inline V4 crs(V4 a, V4 b) { V4 t = vec_madd(vec_perm(a, a, pa), vec_perm(b, b, pb), ZERO()); return vec_nmsub(vec_perm(a, a, pb), vec_perm(b, b, pa), t); } static inline V4 crw(const W& a, V4 b) { V4 t = vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b, b, pb), ZERO()); return vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b, b, pa), t); } static inline V4 crx(const W& a, const W& b) { V4 t = vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b.q, b.q, pb), ZERO()); return vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), t); } struct Mt { V4 v7(V4 p) const { V4 r = vec_sub(p, c.q); return vec_add(crw(a, r), l.q); } V4 v8(V4 p) const { W r; r.q = vec_sub(p, c.q); return vec_add(crx(a, r), l.q); } V4 v4(const W& p) const { V4 r = vec_sub(p.q, c.q); return vec_add(crw(a, r), l.q); } V4 v5(const W& p) const { return vec_add(crw(a, vec_sub(p.q, c.q)), l.q); } V4 v6(const W& p) const { W r; r.q = vec_sub(p.q, c.q); return vec_add(crx(a, r), l.q); } V4 v1(const W& p) const { W r; r.q = vec_sub(p.q, c.q); W t; t.crs(a, r); return vec_add(t.q, l.q); } V4 v2(const W& p) const { W r; r.q = vec_sub(p.q, c.q); r.crs(a, r); return vec_add(r.q, l.q); } V4 v3(V4 p) const { V4 r = vec_sub(p, c.q); return vec_add(crs(a.q, r), l.q); } W z0[6]; W c; W z[6]; W l; W a; void pv(const W& p, W& o) const { W r; r.q = vec_sub(p.q, c.q); W t; t.crs(a, r); o.q = vec_add(t.q, l.q); } };
struct Ev { Cl* a; Cl* b; int m_8; u32 x; const Cp* g; void* h; void* q; float p; u32 st; Rm* m; void* c; Co* d; u16 e1, e2; Ev(Cl* a_, Cl* b_, const Cp* g_, void* h_, float p_, Rm* m_, void* c_, Co* d_) : a(a_), b(b_), m_8(1), g(g_), h(h_), q(0), p(p_), m(m_), c(c_), d(d_) { st = 0; e1 = 0; e2 = 0; } }; struct Wd; extern "C" { void fn_00e3a6e8(Wd* w, Ev& e); void fn_00dfc668(Bd* b, Ev& e); }
struct Ob { virtual ~Ob(); u16 a, b; }; struct Rm : Ob { u32 y; Wd* m_12; Bd* m_16; Bd* m_20; u16 m_24; virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void rm(int k, void* q); int ad(Cl* a, Cl* b, void* c, Co* d, void* h, const Cp* g) __asm__("xg"); };
static inline float dt3(V4 a, V4 b) { UF u; u.q = hsum(vec_madd(a, b, ZERO())); return u.f[0]; }
int Rm::ad(Cl* a, Cl* b, void* c, Co* d, void* h, const Cp* g) { Bd* x = m_16; Bd* y = m_20; V4 p = g->p.q; V4 va = ((Mt*)&x->m_224)->v7(p); V4 vb = ((Mt*)&y->m_224)->v7(p); float pv = dt3(vec_sub(vb, va), g->n.q); Ev e(a, b, g, h, pv, this, c, d); fn_00e3a6e8(m_12, e); if (x->m_516) fn_00dfc668(x, e); if (y->m_516) fn_00dfc668(y, e); if (e.st == 1) { rm(0, d->m_16); return 0xffff; } m_24 = e.e2; return 0; }
// as .xg 00e50fb8
