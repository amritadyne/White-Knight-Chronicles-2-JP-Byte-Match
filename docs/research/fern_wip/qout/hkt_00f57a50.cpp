#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_01057264"); void de(void* p, int n, int cls) __asm__("fn_01057354"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 11)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 11); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_010572f4"); void rs(int n, int s) __asm__("fn_010571c4"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() { d = 0; c = 0x80000000; n = 0; } ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };
struct TE { hkV a, b; void z() { a.zero(); b.zero(); } };
struct TR : RO { int m_8, m_12; Ar<TE> m_16; TR(int n) { m_12 = n; m_8 = 0; for (int k = 0; k < m_12; k++) { TE& e = m_16.ex2(); e.z(); } } };
struct CI { char p[32]; s8 m_32; };
struct SC : RO { float m_8, m_12; Ar<TR*> m_16; SC(const CI& i, int n); };
SC::SC(const CI& i, int n) { m_8 = 0; m_12 = 0; m_16.ss(i.m_32); for (int k = 0; k < m_16.size(); k++) { TR* o = new TR(n); m_16[k] = o; } }
// as ._ZN2SCC1ERK2CIi 00f57a50
// as ._ZN2SCC2ERK2CIi 00f57cc8
