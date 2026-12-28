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
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };
static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; } typedef vector unsigned int U4; typedef vector unsigned char B4;
extern const V4 k1, k2; extern const B4 pa, pb;
static inline V4 crs(V4 a, V4 b) { const V4 b1 = vec_perm(b, b, pb), a1 = vec_perm(a, a, pa); const V4 x = vec_madd(a1, b1, ZERO()); return vec_nmsub(vec_perm(a, a, pb), vec_perm(b, b, pa), x); }
static inline float hs(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); e = vec_add(e, vec_sld(d, d, 4)); union { V4 q; float f[4]; } u; u.q = e; return u.f[0]; }
extern const U4 kn, kw; extern const V4 kh;
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
struct Qu; struct V4_ { V4 q; inline void sr(const Qu& q, const V4_& v); inline void sc(const V4_& a, const V4_& b); }; struct Qu { V4_ v; }; extern "C" void stub_aa(Qu* q, const V4_* a, float f) asm(".fn_00C8AB84");
static inline V4 dot3(V4 a, V4 b) { const V4 d = vec_madd(a, b, ZERO()); V4 e = vec_add(d, vec_sld(d, d, 8)); e = vec_add(e, vec_sld(d, d, 4)); return vec_splat(e, 0); }
inline void V4_::sc(const V4_& a, const V4_& b) { q = vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b.q, b.q, pb), ZERO())); }
inline void V4_::sr(const Qu& q_, const V4_& v_) { const V4 q = q_.v.q; const V4 d = dot3(q, v_.q); const V4 w = vec_splat(q, 3); V4_ c; c.sc(q_.v, v_); V4 r = vec_madd(v_.q, vec_madd(w, w, kh), ZERO()); r = vec_madd(d, q, r); r = vec_madd(w, c.q, r); this->q = vec_add(r, r); }
struct Lm { char p[96]; struct Mt { V4_ a, b, c; V4_& col(int i) { return (&a)[i]; } } m_96; char q[140]; float m_284; void f(float a, float b); };
void Lm::f(float a, float b) { const float m = (b + a) * 0.5f, e = (b - a) * 0.5f; Qu q; stub_aa(&q, &m_96.col(1), -m); m_96.col(0).sr(q, m_96.col(0)); m_96.col(2).sc(m_96.col(0), m_96.col(1)); m_284 = e; }
// as ._ZN2Lm1fEff 00decc38
