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
static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; } typedef vector unsigned int U4; typedef vector unsigned char B4;
extern const V4 k1, k2; extern const B4 pa, pb;
static inline V4 crs(V4 a, V4 b) { V4 x = vec_madd(vec_perm(a, a, pa), vec_perm(b, b, pb), ZERO()); return vec_nmsub(vec_perm(a, a, pb), vec_perm(b, b, pa), x); }
static inline float hs(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); e = vec_add(e, vec_sld(d, d, 4)); union { V4 q; float f[4]; } u; u.q = e; return u.f[0]; }
extern const U4 kn, kw; extern const V4 kh;
static inline V4 sp(float f) { union { float f[4]; V4 q; } m; m.f[0] = f; return vec_splat(m.q, 0); }
struct Wd { char p[805]; u8 m_805, m_806, m_807; }; struct Gd { char p[36]; u32 a : 20, fl : 2, b : 10; }; struct Dc { char p[8]; u8 m_8, m_9; u16 m_10, m_12; }; struct Ob { char p[8]; Wd* m_8; char q[188]; Gd* m_200; char r[20]; Dc m_224; void f(); }; extern "C" void stub_act(Wd*, Gd*) asm(".fn_00E420B8");
struct Dw { u8 m_0, m_1; };
void Ob::f() { Gd* g = m_200; if (g && g->fl) return; if (m_224.m_8 == 5) return; if (!m_8) return; Dc& d = m_224; m_224.m_12 = 0; m_224.m_10 = 0; stub_act(m_8, g); const Dw& e = *(Dw*)&m_8->m_805; const int w = m_8->m_807, m = d.m_9; int a = e.m_0, b = e.m_1; if (unsigned(w & 3) < unsigned(m & 3)) a = ~a; if (w < m) b = ~b; d.m_10 = (d.m_10 & 0x3fff) | (a << 14); d.m_12 = (d.m_12 & 0x3fff) | (b << 14); }
// as ._ZN2Ob1fEv 00df2d68
