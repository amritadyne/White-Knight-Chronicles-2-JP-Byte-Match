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
extern const V4 k1; extern const U4 km, kn, kw;
static inline void rcp(hkV& o, V4 a_) {  const V4 v = vec_sel(a_, k1, km); const V4 e = vec_re(v); o.q = vec_madd(vec_nmsub(e, v, k1), e, e); }
static inline void ad(hkV& o, const hkV& a, const hkV& b) { o.q = vec_add(a.q, b.q); }
static inline void su(hkV& o, const hkV& a, const hkV& b) { o.q = vec_sub(a.q, b.q); }
struct Q { virtual void w0(); virtual void w1(); virtual void w2(); virtual void w3(); virtual void w4(); virtual void w5(); virtual void w6(); virtual void w7(); virtual void w8(); virtual void w9(); virtual void w10(); virtual void w11(); virtual void w12(); virtual void w13(); virtual void w14(); virtual void w15(); virtual void w16(); virtual void w17(); virtual void w18(); virtual void w19(); virtual void w20(); virtual void v(const hkV& a, hkV& b); int pad[3]; hkV m_16, m_32, m_48, m_64, m_80, m_96, m_112, m_128, m_144; void f(const hkV& a, hkV& o); };
void Q::f(const hkV& a, hkV& o) { hkV n, r; n.q = vec_sub(ZERO(), a.q); v(n, r); hkV& p = m_64; ad(p, p, r); hkV i; rcp(i, m_96.q); ad(m_80, p, i); hkV& u = m_112; ad(u, u, r); rcp(i, m_144.q); ad(m_128, u, i); o.q = vec_sub(ZERO(), r.q); }
// as ._ZN1Q1fERK3hkVRS0_ 00e896cc
