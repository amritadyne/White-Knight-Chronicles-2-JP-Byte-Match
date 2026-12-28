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
extern "C" void rsf(void*, int, int) __asm__("fn_010571c4");
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rsf(this, k < c2 ? c2 : k, sizeof(T)); } }
  void ssv(int k, const T& v) { const int o = n; if (k > o) { rv(k); for (int i = o; i < k; i++) d[i] = v; } n = k; }
  void rx1(int k) { if (cap() < k) rsf(this, k, sizeof(T)); }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

struct Mt { float m_0; float m_4; float m_8, m_c, m_10, m_14, m_18, m_1c, m_20, m_24, m_28, m_2c; Mt() { df(); } void df() {m_2c = 0.1f; m_28 = 0.03f; m_24 = 0.3f; m_20 = 0.3f; m_1c = 0.1f; m_18 = 1.8f; m_14 = 1.4f; m_10 = 0.05f; m_c = 0.6f; m_8 = 1.0f; m_4 = 0.0f; m_0 = 0.17f; } };
struct M64 { float f[16]; }; struct Mp { u32 a; const s16* m_4; u32 b, c; int m_10; };
struct Sk : RO { void* m_8; int m_c; u32 p[4]; const int* m_20; u32 q[2]; const Mp* m_2c; };
struct Pl { int m_0; void* m_4; const s16* m_8; int m_c; Pl() : m_c(0) {} void st(int n, void* a, const s16* b) { m_0 = n; m_4 = a; m_8 = b; } void up(M64* d) __asm__("fn_00fcaf90"); };
struct Ob { Ar<Mt> m_0; Ar<u32> m_c; Pl m_18; Ar<M64> m_28; const Sk* m_34; Ar<s16> m_38; Ob(const Sk* s); };
static inline void mk(Ar<s16>& a, const Sk* s, int k) {
  if (s->m_2c->m_10 == k) { a.ssv(k, -1); for (int i = 0; i < s->m_2c->m_10; i++) a[i] = s->m_2c->m_4[i]; }
  else { a.ssv(k, -1); for (int i = 0; i < s->m_2c->m_10; i++) { const int* const v = s->m_20; const int j = v[i]; if (j >= 0) { const s16* const w = s->m_2c->m_4; int r = -1, q = i; do { q = w[q]; if (q < 0) break; r = v[q]; } while (r < 0); a[j] = r; } } }
}
static inline void fin(Ar<M64>& c, Pl& p, int k) { c.ss(k); p.up(c.d); }
Ob::Ob(const Sk* s) : m_34(s) { s->addr(); m_0.ss(1); m_0[0].df(); const int k = s->m_c;
  if (s->m_2c->m_10 != k) { m_38.ssv(k, -1); for (int i = 0; i < s->m_2c->m_10; i++) { const int* const v = s->m_20; const int j = v[i]; if (j >= 0) { const s16* const w = s->m_2c->m_4; int r = -1, q = i; do { q = w[q]; if (q < 0) break; r = v[q]; } while (r < 0); m_38[j] = r; } } }
  else { m_38.ssv(k, -1); for (int i = 0; i < s->m_2c->m_10; i++) m_38[i] = s->m_2c->m_4[i]; }
  
  m_18.m_0 = k; m_18.m_4 = s->m_8; m_18.m_8 = &m_38[0]; m_28.ss(k); m_18.up(&m_28[0]); }
// as ._ZN2ObC1EPK2Sk 00fc5e80
