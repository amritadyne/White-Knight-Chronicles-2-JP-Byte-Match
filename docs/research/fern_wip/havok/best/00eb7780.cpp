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
static inline V4 h4(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(e, e, 4)); }
static inline V4 hs(V4 d) { const V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(d, d, 4)); }
static inline float dt(const W& a, const W& b) { return fst(hs(vec_madd(a.q, b.q, ZERO()))); }
static inline float d4(const W& a, const W& b) { return fst(h4(vec_madd(a.q, b.q, ZERO()))); }
static inline float fa(float x) { float r; __asm__("fabs %0,%1" : "=f"(r) : "f"(x)); return r; }
static inline W dff(const W& a, const W& b) { W r; r.sub(a, b); return r; }
struct Gs { u32 z[6]; float m_24; }; extern Gs g __asm__("g_0141e160"); typedef __vector unsigned char VB; typedef __vector signed int VI; typedef __vector unsigned int VU;
struct Vt { W a, b, c; const W& p(int i) const { return (&a)[i]; } }; struct Ed { const Vt* v; int z[3]; }; struct Tri { const Vt& g(int i) const { return *e[i].v; } W n; Ed e[3]; float d; }; struct Pt { W& operator[](int i) { return d[i]; } const W& operator[](int i) const { return d[i]; } W* d; int z[3]; }; struct Sx { char z[144]; Pt a, b, c; int n; void f(void* m, const Tri* t, W* o); };
extern const W zo __asm__("lbl_01557280"); extern "C" { void ba_(const W&, const W&, const W&, const W&, W*) __asm__("._00ede1ac"); void bi_(const W&, const W&, const W&, const W&, u32) __asm__("._00ede1ac"); void bv_(const W&, const W&, const W&, const W&, ...) __asm__("._00ede1ac"); const Tri* nx_(void*, const Tri*) __asm__("._00ec0950"); }
static inline void am(W& o, const W& a, float t) { o.q = vec_madd(a.q, sp(t), o.q); }
struct Q8 { union { float f[4]; V4 q; }; };
static inline void bw(const W& p, const W* v, W* o) { ba_(p, v[0], v[1], v[2], o); } static inline void bx(const W& p, const Pt& v, W* o) { ba_(p, v.d[0], v.d[1], v.d[2], o); }
static inline void ms_(W& o, const W& a, const SR& k) { o.q = vec_madd(a.q, k.v, ZERO()); } static inline void am_(W& o, const W& a, const SR& k) { o.q = vec_madd(a.q, k.v, o.q); } static inline void mz(W& o, const W& a, float k) { o.q = vec_madd(a.q, sp(k), ZERO()); } static inline void ma(W& o, const W& b, const W& a, float k) { o.q = vec_madd(a.q, sp(k), b.q); } static inline void co(W& o, const W& a, const W& b, const W& c, float x, float y, float z) { V4 r = vec_madd(a.q, sp(x), ZERO()); r = vec_madd(b.q, sp(y), r); o.q = vec_madd(c.q, sp(z), r); } static inline void cp_(W& o, const W* a, float x, float y, float z) { V4 r = vec_madd(a[0].q, sp(x), ZERO()); r = vec_madd(a[1].q, sp(y), r); o.q = vec_madd(a[2].q, sp(z), r); } static inline bool in3(const float* f) { return !(f[0] < 0.0f) && !(f[4] < 0.0f) && !(f[8] < 0.0f); } static inline bool ou(const float* f) { return f[0] < 0.0f || f[4] < 0.0f || f[8] < 0.0f; } static inline bool ge0(float x) { return x >= 0.0f; } static inline bool lt0(float x) { return x < 0.0f; } static inline void cpv(W& a, const W& b) { a.q = b.q; }
void Sx::f(void* m, const Tri* t, W* o) { float l[12] __attribute__((aligned(16)));  Pt& C = c; for (int i = 0; i < 10; i++) { { const W& a0 = t->e[0].v->a; W& c0 = C[0]; c0 = a0; const W& a1 = t->e[1].v->a; W& c1 = C[1]; c1 = a1; const W& a2 = t->e[2].v->a; W& c2 = C[2]; c2 = a2; } ba_(zo, C.d[0], C.d[1], C.d[2], (W*)l); if (!(((float*)l)[0] < 0.0f) && !(((float*)l)[4] < 0.0f) && !(((float*)l)[8] < 0.0f)) break; t = nx_(m, t); }
 Pt& A = a; Pt& B = b; { const Vt& v = *t->e[0].v; A.d[0] = v.b; B.d[0] = v.c; } { const Vt& v = *t->e[1].v; A.d[1] = v.b; B.d[1] = v.c; } { const Vt& v = *t->e[2].v; A.d[2] = v.b; B.d[2] = v.c; }  n = 3; W r; { const V4 k = sp(((float*)l)[0]); const W& x = A[0]; r.q = vec_madd(x.q, k, ZERO()); } { const V4 k = sp(((float*)l)[4]); const W& x = A[1]; r.q = vec_madd(x.q, k, r.q); } { const V4 k = sp(((float*)l)[8]); const W& x = A[2]; r.q = vec_madd(x.q, k, r.q); } o[1] = r; o[2].at(0) = -t->d; o[0].q = vec_sub(ZERO(), t->n.q); }
// as ._ZN2Sx1fEPvPK3TriP1W 00eb7780
