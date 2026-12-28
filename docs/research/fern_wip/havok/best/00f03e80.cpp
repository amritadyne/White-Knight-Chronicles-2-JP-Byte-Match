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
static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; } typedef vector unsigned int U4;
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
extern const V4 k1; extern const U4 km, kn, kw; typedef vector unsigned char B4; extern const B4 pa, pb;
static inline V4 rc(V4 v) { const V4 e = vec_re(v); return vec_madd(vec_nmsub(e, v, k1), e, e); }
struct Q { hkV m_0, m_16, m_32, m_48; void f(const hkV& a, const hkV& qa, const hkV& b, const hkV& qb, float dt); };
static inline void ms(hkV& o, const hkV& i, float f) { union { float f[4]; V4 q; } m; m.f[0] = f; const V4 s = vec_splat(m.q, 0); o.q = vec_madd(i.q, s, ZERO()); }
union UF { float f[4]; V4 q; };
void Q::f(const hkV& a_, const hkV& qa, const hkV& b_, const hkV& qb, float dt) { hkV r; const hkV& qa_ = qa; UF t2; UF t1; m_0 = a_; hkV& v = m_32; v.q = vec_sub(b_.q, a_.q); t1.f[0] = dt; const V4 s1 = vec_splat(t1.q, 0); v.q = vec_madd(v.q, s1, ZERO()); m_16 = qa; const V4 a = vec_ld(0, (const float*)&qa); const V4 b = vec_ld(0, &qb.q); const V4 a1 = vec_perm(a, a, pa); const V4 b1 = vec_perm(b, b, pb); V4 x = vec_madd(a1, b1, ZERO()); V4 d = vec_madd(b, a, ZERO()); t2.f[0] = dt + dt; const V4 a2 = vec_perm(a, a, pb); const V4 b2 = vec_perm(b, b, pa); x = vec_nmsub(a2, b2, x); const V4 bw = vec_splat(b, 3); const V4 aw = vec_splat(a, 3); x = vec_nmsub((*(volatile const V4*)&qa.q), bw, x); x = vec_madd(qb.q, aw, x); const V4 d1 = vec_sld(d, d, 8); d = vec_add(d, d1); const V4 d2 = vec_sld(d, d, 4); d = vec_add(d, d2); d = vec_splat(d, 0); r.q = vec_sel(x, d, kw); hkV& w = m_48; const V4 s2 = vec_splat(t2.q, 0); w.q = vec_madd(r.q, s2, ZERO()); if (((float*)&r)[3] < 0.0f) w.q = vec_sub(ZERO(), w.q); }
// as ._ZN1Q1fERK3hkVS2_S2_S2_f 00f03e80
