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
static inline int bi(float f) { union { float f; int i; } u; u.f = f; return u.i; } static inline float fb(int i) { union { float f; int i; } u; u.i = i; return u.f; }
int f_(float f) { const int i = bi(f); const int ex = ((u32)i >> 23) & 255; const int e = ex - 127; const int k = 23 - e; const int sm = (ex - 151) >> 31; const int rs = (k & sm); const int s0 = (23 & sm); const int s = s0 - rs; const int z0 = i & 0x7fffffff; const int l0 = ex - 150; const int z1 = z0 - 1; const int z = z1 >> 31; const int x = (i & ~z); const int ns = ~sm; const int hm = (int)0xff800000 >> s; const int m = (hm | ns); const int neg = e >> 31; const int nn = ~neg; const int sg = x >> 31; const int one = 0x800000 >> e; const int u0 = (sg & one); const int nf = -((x & ~m)); const int up = (u0 & nf); const int xx = (x & nn); const int w0 = (up + xx); const int w1 = w0 & 0x7fffff; const int h0 = nn & 0x800000; const int h1 = (sg & neg); const int h2 = h1 & 0x800000; const int w2 = (w1 | h0); const int b = (w2 | h2); const int v = (b & m); const int r0 = v * 2; const int r1 = r0 - 1; const int r2 = (r1 | sg); const int r3 = r2 - v; const int r = r3 + 1; const int ls = (l0 & ns); return (r >> rs) << ls; }
// as ._Z2f_f 00c8bee4
