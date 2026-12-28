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
struct hkV { V4 q; hkV() {} hkV(const hkV& o) { q = o.q; } void operator=(const hkV& o) { q = o.q; } void zero() { const V4 z = {0,0,0,0}; q = z; } };

extern const V4 g_z, g_sm, g_in; extern const V4 g_i[]; extern V4 g_gz;
struct Ib { hkBool m_0, m_1; s16 m_2; void* m_4; s16 m_8, m_10; void* m_12; void* m_16; RO** m_20; int m_24; hkBool m_28x, m_29, m_30; char x; hkV m_32, m_48; Ib() { m_0 = true; m_1 = true; m_8 = 0; m_10 = 1; m_2 = 0; m_12 = 0; m_4 = 0; m_16 = 0; } }; struct Is : Ib {  Is(RO* const* e, int n, const hkV& g); };
static inline void cw(void* d, const void* s, int n) { u32* a = (u32*)d; const u32* b = (const u32*)s; const int k = (u32)n >> 2; for (int i = 0; i < k; i++) a[i] = b[i]; }
Is::Is(RO* const* e, int n, const hkV& g) {  m_48 = g;
  const int by = n * 4; m_20 = (RO**)TM->al(by, 40); m_24 = n; m_30 = true; cw(m_20, e, by); for (int i = 0; i < n; i++) m_20[i]->addr();
  m_29 = false; m_32.q = g_z; { union { V4 q; float f[4]; } u; u.f[0] = 0.001f; V4 d = vec_andc(vec_sub(g.q, g_gz), g_sm); V4 e_ = vec_splat(u.q, 0); m_28x = !vec_all_eq((vector signed int)vec_or(g_i[14], (V4)vec_cmpge(e_, d)), vec_splat_s32(-1)); } }
// as ._ZN2IsC1EPKP2ROiRK3hkV 00d82aa8
// as ._ZN2IsC2EPKP2ROiRK3hkV 00d83850
