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
struct T4 { int a, b, c, d; }; extern T4 tab[]; extern float ftb[];
struct Cy { char p[32]; hkV m_32, m_48, m_64, m_80; const hkV& at(int i) const { return (&m_32)[i]; } void f(const u16* ix, int n, hkV* o) const; };
static inline void sw(hkV& o, u32 k) { union { u32 u[4]; V4 q; } w; w.q = o.q; w.u[3] = k | 0x3f000000; o.q = w.q; }
static inline V4 ls(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return m.q; }
static inline void am(hkV& o, const hkV& a, float f) { union { float f[4]; V4 q; } m; m.f[0] = f; const V4 s = vec_splat(m.q, 0); o.q = vec_madd(a.q, s, o.q); }
void Cy::f(const u16* ix, int n, hkV* o) const { for (int i = 0; i < n; i++) { *o = at(tab[ix[0]].a); am(*o, m_80, ftb[ix[0]]); sw(*o, ix[0]); ix++; o++; } }
// as ._ZNK2Cy1fEPKtiP3hkV 00d93b88
