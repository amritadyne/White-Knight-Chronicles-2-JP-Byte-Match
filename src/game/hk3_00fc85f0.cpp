#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_01057264"); void de(void* p, int n, int cls) __asm__("fn_01057194"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 27)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 27); }
  void addr() const __asm__("fn_01057274"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_010572f4"); void rs(int n, int s) __asm__("fn_010571c4"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  static void cpy(T* d, const T* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }
  Ar& operator=(const Ar& o) { if (cap() < o.n) { if (c >= 0) TM->de(d, cap() * sizeof(T), 24); d = (T*)TM->al(o.n * sizeof(T), 24); c = o.n | (c & 0x40000000); } n = o.n; cpy(d, o.d, n); return *this; }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

struct Pd : RO { Ar<RO*> m_8, m_20; Ar<u32> m_32; u32 m_44; Pd(const Ar<RO*>& a, const Ar<RO*>& b, u32 u, const Ar<u32>& c); virtual ~Pd(); };
static inline void aa(Ar<RO*>& a) { for (int i = 0; i < a.n; i++) { if (a[i]) a[i]->addr(); } }
Pd::Pd(const Ar<RO*>& a, const Ar<RO*>& b, u32 u, const Ar<u32>& c) : m_44(u) { m_8 = a; m_20 = b; aa(m_8); aa(m_20); m_32 = c; }
// as ._ZN2PdC1ERK2ArIP2ROES5_jRKS0_IjE 00fc85f0
// as ._ZN2PdC2ERK2ArIP2ROES5_jRKS0_IjE 00fc8968
