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
struct AB; void rsf(AB* a, int n, int s) __asm__("fn_00c86700"); void rsv(void* a, int n, int s) __asm__("fn_00c86700"); void rsr(AB& a, int n, int s) __asm__("fn_00c86700"); void rsl(unsigned long a, int n, int s) __asm__("fn_00c86700"); struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const unsigned long a = (unsigned long)this; const int o = cap(); if (o < k) { int c2 = 2 * o; rsl(a, k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  T* xb(int k) { const int o = n; ss(o + k); return d + o; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

struct Pt { RO* m_0; RO* m_4; u8 m_8; int m_12; u8 m_16; void* m_20; u32 m_24, m_28; };
int cn(int t, int n) __asm__("fn_00d75c9c"); void cpm(void* d, const void* s, int n) __asm__("fn_00c86d2c");
struct Bs0 : RO { }; struct Mt : Bs0 { Ar<Pt> m_8; Ar<u16> m_20; Ar<u32> m_32; int m_44; Mt(const Pt* p, int n); virtual ~Mt(); };
Mt::Mt(const Pt* p, int n) { m_44 = 0; int a = 0, b = 0;
  for (int i = 0; i < n; i++) { const int c = cn(p[i].m_8, p[i].m_12); switch (p[i].m_16) { case 1: a += c; break; case 2: b += c; break; } }
  m_20.rv(a); m_32.rv(b); m_8.ss(n);
  for (int i = 0; i < n; i++) { Pt& e = m_8[i]; const Pt& s = p[i]; e = s; e.m_0->addr(); if (e.m_4) e.m_4->addr();
    switch (s.m_16) { case 1: { const int c = cn(s.m_8, s.m_12); u16* d = m_20.xb(c); cpm(d, s.m_20, c * 2); e.m_20 = d; break; }
    case 2: { const int c = cn(s.m_8, s.m_12); u32* d = m_32.xb(c); cpm(d, s.m_20, c * 4); e.m_20 = d; break; } } } }
// as ._ZN2MtC1EPK2Pti 00d74f50
// as ._ZN2MtC2EPK2Pti 00d753d8
