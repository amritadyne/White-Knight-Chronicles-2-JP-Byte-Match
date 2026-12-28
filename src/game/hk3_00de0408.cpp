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

#include <ppu_intrinsics.h>
struct S0_ : RO { u32 m_8; S0_() : m_8(0) {} virtual ~S0_() {} }; struct Sh : S0_ { int m_c; Sh(int t) : m_c(t) {} virtual ~Sh() {} };
struct Hf : Sh { int m_10, m_14; float m_18; hkBool m_1c; char m_1d; hkV m_20, m_30, m_40, m_50; 
  Hf() : Sh(13) {} virtual ~Hf() {}
  virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual float ha(int x, int z) const; virtual hkBool fl() const; };
static inline float mx2(float a, float b) { return (float)__fsel((double)(a - b), (double)a, (double)b); } static inline float mn2(float a, float b) { return (float)__fsel((double)(a - b), (double)b, (double)a); }
struct Cf : Hf { Ar<u16> m_60; hkBool m_6c; float m_70, m_74; Cf(const Hf* o); virtual ~Cf() {} virtual float ha(int, int) const; virtual hkBool fl() const; u16 cp(float h) const { return (u16)(int)((h - m_70) / m_74); } int ix(int x, int z) const { return z * m_10 + x; } void sv(int x, int z, float h) { m_60[z * m_10 + x] = cp(h); } };
Cf::Cf(const Hf* o) { m_10 = o->m_10; m_14 = o->m_14; m_1d = true; m_6c = o->fl(); m_18 = o->m_18; m_20 = o->m_20; m_30 = o->m_30; m_40 = o->m_40; m_50 = o->m_50;
  m_60.ss(m_10 * m_14); float lo = 3.40282e38f, hi = -3.40282e38f;
  for (int z = 0; z < m_14; z++) for (int x = 0; x < m_10; x++) { const float h = o->ha(x, z); lo = mn2(h, lo); hi = mx2(h, hi); }
  m_70 = lo; m_74 = (hi - lo) / 65535.0f;
  for (int z = 0; z < m_14; z++) for (int x = 0; x < m_10; x++) m_60[ix(x, z)] = cp(o->ha(x, z)); }
// as ._ZN2CfC1EPK2Hf 00de0408
// as ._ZN2CfC2EPK2Hf 00de0cd8
