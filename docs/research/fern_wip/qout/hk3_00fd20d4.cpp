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
struct Al { struct P { u16 m, v; } t[3]; }; extern const Al kt; struct Fl { void or2(u16 m) { s |= m; } void or3(int m) { s = (u16)(s | m); } u16 s; void or_(int m) { s |= m; } void clr(u16 m) { s &= ~m; } u16 get(u16 m) const { return s & m; } }; struct Md { char p[12]; u8 m_12, m_13; char q[2]; Fl m_16; void f(); bool gt(u16 m) const { return (m_16.s & m) != 0; } void cl(u16 m) { m_16.s &= ~m; } };
void Md::f() { if (m_12 == 19) { const u8 v = m_13; m_13 = 0; m_12 = v; m_16.or_(1024); } if (m_12 == 24 || m_12 == 31) { const Al l = kt; for (int i = 0; i < 3; i++) if ((u16)(m_16.s & l.t[i].m)) { m_13 = l.t[i].v; m_16.clr(l.t[i].m); } } }
// as ._ZN2Md1fEv 00fd20d4
