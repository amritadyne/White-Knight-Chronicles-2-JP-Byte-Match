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
struct Aa { hkV mn, mx; }; template <class T> struct As { T* d; int n; int c; As(T* p, int s, int k) : d(p), n(s), c(k | 0x80000000) {} };
struct R0 { virtual ~R0(); u16 a, m_6; R0() : m_6(1) {} }; struct R1 : R0 { int m_8, m_12; R1(int t) : m_8(0), m_12(t) {} virtual ~R1(); }; struct R2 : R1 { float m_16; R2(int t, float r) : R1(t), m_16(r) {} virtual ~R2(); };
struct R3 : R2 { hkV m_32, m_48; As<char> m_64; int m_76; As<char> m_80; int m_92; R3(char* v, int n, char* p, int np, const Aa& a, float r); virtual ~R3(); };
static inline void st(hkV& o, const hkV& a, const hkV& b) { o.q = vec_sub(a.q, b.q); } static inline void ad(hkV& o, const hkV& a, const hkV& b) { o.q = vec_add(a.q, b.q); } static inline void ml(hkV& o, float f) { o.q = vec_madd(o.q, sp(f), ZERO()); } static inline void ml2(hkV& o, float f) { union { float f[4]; V4 q; } m; m.f[0] = f; const V4 s = vec_splat(m.q, 0); o.q = vec_madd(o.q, s, ZERO()); }
static inline hkV sb(const hkV& a, const hkV& b) { hkV r; r.q = vec_sub(a.q, b.q); return r; } static inline hkV sm(const hkV& a, const hkV& b) { hkV r; r.q = vec_add(a.q, b.q); return r; }
R3::R3(char* v, int n, char* p, int np, const Aa& a, float r) : R2(6, r), m_64(v, (n + 3 & ~3) / 4, (n + 3 & ~3) / 4), m_76(n), m_80(p, np, np), m_92(0) { st(m_32, a.mx, a.mn); ml2(m_32, 0.5f); ad(m_48, a.mn, a.mx); ml2(m_48, 0.5f);}
// as ._ZN2R3C1EPciS0_iRK2Aaf 00d8e31c
