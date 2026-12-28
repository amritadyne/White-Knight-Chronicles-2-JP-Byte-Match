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
static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
struct Tr { hkV a, b, c, d; Tr() {} Tr(const Tr& t) { for (int i = 0; i < 4; i++) (&a)[i] = (&t.a)[i]; } const hkV& col(int i) const { return (&a)[i]; } };
struct Cp { char p[16]; float m_16; float q[3]; hkV m_32, m_48; void ab(const Tr& t, float r, hkV* o) const; };
static inline void st(hkV& a, V4 b) { a.q = b; }
static inline void tp(hkV& o, const Tr& t, const hkV& p) { V4 x = vec_madd(vec_splat(p.q, 0), t.a.q, t.d.q); x = vec_madd(vec_splat(p.q, 1), t.b.q, x); x = vec_madd(vec_splat(p.q, 2), t.c.q, x); o.q = x; }
struct Ab2 { hkV m, x; void ex(V4 k) { m.q = vec_sub(m.q, k); x.q = vec_add(x.q, k); } void in(const hkV& p) { m.q = vec_min(m.q, p.q); x.q = vec_max(x.q, p.q); } void se(const hkV& p) { m = p; x = p; } }; static inline void mi(hkV& o, const hkV& a, const hkV& b) { o.q = vec_min(a.q, b.q); } static inline void ma(hkV& o, const hkV& a, const hkV& b) { o.q = vec_max(a.q, b.q); }
static inline void tr2(hkV* o, const Tr& t0, const hkV* p, int n) { Tr t; { const hkV* const g = &t0.a; const V4 a = g[0].q, b = g[1].q, c = g[2].q, d = g[3].q; hkV &r0 = t.a, &r1 = (&t.a)[1], &r2 = (&t.a)[2], &r3 = (&t.a)[3]; r0.q = a; r1.q = b; r2.q = c; r3.q = d; } const hkV &a = t.col(0), &b = t.col(1), &c = t.col(2), &d = t.col(3); for (int i = 1; i >= 0; i--) { const hkV& q = p[i]; V4 x = vec_madd(vec_splat(q.q, 0), a.q, d.q); x = vec_madd(vec_splat(q.q, 1), b.q, x); x = vec_madd(vec_splat(q.q, 2), c.q, x); o[i].q = x; } }
void Cp::ab(const Tr& t, float r, hkV* o) const { const V4 k = sp(m_16 + r); hkV z[2]; tr2(z, t, &m_32, 2); hkV &v = (&((Ab2*)o)->m)[1]; ((Ab2*)o)->m.q = vec_sub(vec_min(z[0].q, z[1].q), k); ma(v, z[0], z[1]); v.q = vec_add(v.q, k); }
// as ._ZNK2Cp2abERK2TrfP3hkV 00d8b37c
