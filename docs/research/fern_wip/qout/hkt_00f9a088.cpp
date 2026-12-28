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
  Ar() { d = 0; n = 0; c = 0x80000000; } ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  void ss2(int k, const T& v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; } int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

struct Q { int x; }; struct P2 { int p[4]; int m_16, m_20; }; struct P1 { int m_0; P2* m_4; };
struct Sc : RO { float m_8, m_12; Ar<s8> m_16, m_28; P1* m_40; Ar<u32> m_44; float m_56; Sc(P1* p); };
Sc::Sc(P1* p) : m_40(p) { m_56 = -1.0f; m_12 = -1.0f; m_8 = 0.0f; if (p) { m_16.rv(16); m_16.ss2(m_40->m_4->m_16, -1); m_28.rv(16); m_28.ss2(m_40->m_4->m_20, -1); } }
// as ._ZN2ScC1EP2P1 00f9a088
// as ._ZN2ScC2EP2P1 00f9a4e0
