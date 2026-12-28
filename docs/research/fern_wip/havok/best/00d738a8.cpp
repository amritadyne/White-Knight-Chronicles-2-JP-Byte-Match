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
extern const V4 k1, k2; static inline B4 pb_() { const B4 z = {8,9,10,11,0,1,2,3,4,5,6,7,12,13,14,15}; return z; }  static inline B4 pa_() { const B4 z = {4,5,6,7,8,9,10,11,0,1,2,3,12,13,14,15}; return z; } 
static inline V4 crs(V4 a, V4 b) { V4 x = vec_madd(vec_perm(a, a, pa_()), vec_perm(b, b, pb_()), ZERO()); return vec_nmsub(vec_perm(a, a, pb_()), vec_perm(b, b, pa_()), x); }
static inline float hs(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); e = vec_add(e, vec_sld(d, d, 4)); union { V4 q; float f[4]; } u; u.q = e; return u.f[0]; }
typedef void VV;
struct V4_; static inline float hs3(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); e = vec_add(e, vec_sld(d, d, 4)); union { V4 q; float f[4]; } u; u.q = e; return u.f[0]; }
struct V4_ { V4 q; inline void ss(const V4_& a, const V4_& b) { q = vec_sub(a.q, b.q); } inline void sc(const V4_& a, const V4_& b) { q = vec_nmsub(vec_perm(a.q, a.q, pb_()), vec_perm(b.q, b.q, pa_()), vec_madd(vec_perm(a.q, a.q, pa_()), vec_perm(b.q, b.q, pb_()), ZERO())); } inline float dt(const V4_& b) const { return hs3(vec_madd(q, b.q, ZERO())); } };
int f_(const V4_& p, const V4_& a, const V4_& b, const V4_& c, float t) { V4_ ab, ac, e1, e2, n, q; e1.ss(b, a); ac.ss(b, p); e2.ss(c, a); ab.ss(a, p); n.sc(e1, e2); q.sc(ab, ac); if (q.dt(n) < t) return 0; V4_ d; d.ss(c, p); V4_ r; r.sc(ac, d); if (r.dt(n) < t) return 0; V4_ u; u.sc(d, ab); return !(u.dt(n) < t); }
// as ._Z2f_RK3V4_S1_S1_S1_f 00d738a8
