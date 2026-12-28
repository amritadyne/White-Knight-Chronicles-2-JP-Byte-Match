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
struct Cn { char p[96]; hkV m_96, m_112, m_128; }; struct W { char p[116]; Cn* m_116; }; struct Ph { int a, b; W* m_8; char p[36]; int m_48[4], m_64[4]; void f(const hkV* ab); }; extern const hkV c1; extern hkV c2;
static inline void sc(hkV& u, const hkV& v, const hkV& off, const hkV& s) { u.q = vec_add(v.q, off.q); u.q = vec_madd(u.q, s.q, ZERO()); u.q = vec_min(u.q, c1.q); u.q = vec_max(u.q, c2.q); }
struct F4 { float f[4]; };
static inline void cv(int* o, F4& R) { o[0] = (int)R.f[0]; o[1] = (int)R.f[1]; o[2] = (int)R.f[2]; o[3] = (int)R.f[3]; }
void Ph::f(const hkV* ab) { const Cn* c = m_8->m_116; const hkV& s = c->m_128; hkV u; F4& r = *(F4*)&u; sc(u, ab[0], c->m_96, s); cv(m_48, r); sc(u, ab[1], c->m_112, s); cv(m_64, r); char* b = (char*)m_48; b[15] = 0; b[12] = 0; b[13] = 0; b[14] = 0; b[28] = 0; b[29] = 0; b[30] = 0; }
// as ._ZN2Ph1fEPK3hkV 00e01db4
