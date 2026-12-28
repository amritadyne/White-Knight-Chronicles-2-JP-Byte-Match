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
struct MSt { u32 z[4]; u32 m_16; u32 y[7]; u32 m_48; }; extern __thread MSt* tms __asm__("tls_00e36834_0"); static inline u32 tb() { u32 v; __asm__ volatile ("mftb %0" : "=r"(v)); return v; } struct E3 { const char* n; u32 t; u32 w; }; struct E4 { const char* n; u32 t; u32 w; const char* m; }; static inline void tm(const char* n) { MSt* s = tms; if (s->m_48 > s->m_16) { E3* e = (E3*)s->m_16; e->n = n; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tl(const char* n, const char* m) { MSt* s = tms; const u32 p = s->m_16; if (s->m_48 > p) { E4* e = (E4*)p; e->n = n; e->m = m; e->t = tb(); s->m_16 = (u32)(e + 1); } } static inline void tpc(W* o, const Tf4& tin, const W* v, int n) { Tf4 t; { const V4* const z = (const V4*)&tin; const V4 a0 = z[0], b0 = z[1], c0 = z[2], d0 = z[3]; W* const q = &t.c0; q[0].q = a0; q[1].q = b0; q[2].q = c0; q[3].q = d0; } for (int i = n - 1; i >= 0; i--) tp(o[i], t, v[i]); }
struct Sh { u32 z[4]; float r; u32 y[3]; W v[3]; }; struct Bo { const Sh* s; u32 k; const Tf4* m; const Bo* p; }; struct In { u32 z[8]; float tol; }; struct Fw { float a, b, c, w; }; struct Cp { W p, n; float di() const { return n.at(3); } }; static inline void c1(Cp& o, const Cp& i) { const V4 a = i.p.q, b = i.n.q; o.p.q = a; o.n.q = b; } static inline void c2(Cp& o, const Cp& i) { const V4* z = (const V4*)&i; const V4 a = z[0], b = z[1]; V4* q = (V4*)&o; q[0] = a; q[1] = b; } static inline void c3(Cp& o, const Cp& i) { const V4* z = (const V4*)&i; const V4 a = z[0], b = z[1]; o.p.q = a; o.n.q = b; } static inline void c4(Cp& o, const Cp& i) { V4* q = (V4*)&o; q[0] = i.p.q; q[1] = i.n.q; } static inline void c5(Cp& o, const Cp& i) { o.n = i.n; o.p = i.p; } struct Cpt { void set(const Cp& i) { c = i; } Cp c; const Bo* a; const Bo* b; }; struct Tc { u32 x[5]; };
struct Pc { float eo; Pc() : eo(3.40282002e38f) {} virtual void a0(); virtual void a1(); virtual void ad(const Cpt& c); ~Pc() {} }; struct Fp : Pc { Pc& in; Fp(Pc& c) : in(c) {} virtual void ad(const Cpt& c); };
static inline void adc(Pc& c, const Cpt& e) { c.ad(e); } struct BC { hkBool h; BC() { h.m_bool = 0; } virtual void rs(); virtual void a1(); virtual void ad(const Bo& a, const Bo& b); ~BC() {} }; struct Fb : BC { BC& in; Fb(BC& c) : in(c) {} virtual void ad(const Bo& a, const Bo& b); };
extern "C" void cvt(const W* c, float ra, const W* t, float rb, const Tc& tc, float tol, int fl, Cp* o) __asm__("fn_00edc0a0"); extern "C" void stc_(const W* v, Tc& c) __asm__("fn_00eddd60");
/* after momusdigital/fnv_decomp, hkpCapsuleTriangleAgent */
static inline float& w4_(W& v) { return ((Fw&)v).w; }
struct Hh { Cp h[3]; }; static inline void hits(const Bo& a, const Bo& b, const In& in, const Tc& tc, Hh& h) { const Sh* const sa = a.s; const Sh* const sb = b.s; W ca[2]; W tr[3]; tpc(ca, *a.m, sa->v, 2); tpc(tr, *b.m, sb->v, 3); cvt(ca, sa->r, tr, sb->r, tc, in.tol, 0, h.h); }
static inline void pen(const Bo& a, const Bo& b, const In& in, BC& c, const Tc& tc) { Hh h; hits(a, b, in, tc, h); const float d0 = h.h[0].di(), d1 = h.h[1].di(); if (h.h[0].di() < 0 || h.h[1].di() < 0) c.ad(a, b); }
static inline void clo(const Bo& a, const Bo& b, const In& in, Pc& c, const Tc& tc) { Cpt e; e.a = &a; e.b = &b; Hh h; hits(a, b, in, tc, h); const float d0 = h.h[0].di(), d1 = h.h[1].di(); if (h.h[0].di() < h.h[1].di()) { if (!(h.h[0].di() < in.tol)) return; e.set(h.h[0]); } else { if (!(h.h[1].di() < in.tol)) return; e.set(h.h[1]); } c.ad(e); }
struct Ag { u32 z[5]; Tc tc; void gp(const Bo& a, const Bo& b, const In& in, BC& c); void gc(const Bo& a, const Bo& b, const In& in, Pc& c); }; static inline void g(const Bo& a, const Bo& b, const In& in, Pc& c, const Tc& tc) { tm("TtCapsTriangle"); clo(a, b, in, c, tc); tm("Et"); } void Ag::gc(const Bo& a, const Bo& b, const In& in, Pc& c) { Fp f(c); g(b, a, in, f, tc); }
// as ._ZN2Ag2gcERK2BoS2_RK2InR2Pc 00db84e0
