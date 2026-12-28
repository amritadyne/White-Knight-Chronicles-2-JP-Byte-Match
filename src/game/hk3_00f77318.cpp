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
extern "C" void rsf(void*, int, int) __asm__("fn_00c86700");
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  template <class C> void al(const C* c) { rx((c->m_20 + 3) & ~3); ssv(c->m_20, 0u); } void rx(int k) { if (cap() < k) rsf(this, k, sizeof(T)); } void ssv(int k, const T& v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

struct Cin { u32 a[4]; int m_10; u32 b[3]; int m_20; };
struct V48 { float f[12]; };
struct Sv__ { const Cin* m_0; Ar<int> m_4; Ar<V48> m_10; Ar<int> m_1c; Ar<u32> m_2c_; 
};
static inline void ini(Ar<u32>& q, const Cin* c) { q.rx((c->m_20 + 3) & ~3); q.ssv(c->m_20, 0u); } static inline void ini2(Ar<u32>* q, int n) { q->rx((n + 3) & ~3); q->ssv(n, 0u); }
struct Sw { const Cin* m_0; Ar<V48> m_4; Ar<V48> m_10; Ar<int> m_1c; hkBool m_28, m_29; Ar<u32> m_2c; Sw(int mode, const Cin* c, const void* const* v); };
extern "C" void cpy(void* d, const void* s, int n) __asm__("fn_01057484");
Sw::Sw(int mode, const Cin* c, const void* const* v) : m_0(c) {
  const int n = m_0->m_10; m_10.ss(n); m_4.ss(n); m_1c.ss(n);
  if (mode == 1) { const int k = m_0->m_10; cpy(m_4.d, *v, k * 48); for (int i = 0; i < k; i++) m_1c.d[i] = 2; m_29 = true; m_28 = false; }
  else { const int k = m_0->m_10; cpy(m_10.d, *v, k * 48); for (int i = 0; i < k; i++) m_1c.d[i] = 1; m_29 = false; m_28 = true; }
  m_2c.rx((m_0->m_20 + 3) & ~3); const int w = m_0->m_20; m_2c.ssv(w, 0u); }
// as ._ZN2SwC1EiPK3CinPKPKv 00f77318
// as ._ZN2SwC2EiPK3CinPKPKv 00f776a8
