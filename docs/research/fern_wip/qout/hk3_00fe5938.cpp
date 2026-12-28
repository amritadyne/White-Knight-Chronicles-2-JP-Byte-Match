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
struct Mo { char p[24]; float m_24; }; extern Mo kg; struct Rt { V4 a, b, c; }; struct Bd { char p[48]; V4 m_48; char q[16]; Rt m_80; };
struct J { V4 m_0, m_16; float m_32[4]; }; struct In { V4 m_0; float m_16, q[3]; float m_32, q2[3]; float m_48, q3[3]; float m_64; }; struct Pr { char p[32]; float m_32; char q[124]; Bd* m_160; char q2[12]; Bd* m_176; };
static inline V4 rt(const Rt& t, V4 v) { const V4 x = vec_splat(v, 0), y = vec_splat(v, 1), z = vec_splat(v, 2); V4 r = vec_madd(x, t.a, ZERO()); r = vec_madd(y, t.b, r); return vec_madd(z, t.c, r); }
void f_(const In* i, const Pr* p, J** o) {J* j = *o; const Bd* b = p->m_176; const V4& n = i->m_0; const float f = i->m_64; const V4 nn = vec_sub(ZERO(), n); const Bd* a = p->m_160; const V4 r0 = rt(a->m_80, n); j->m_0 = r0; const V4 r1 = rt(b->m_80, nn); j->m_16 = r1; V4 s = vec_madd(vec_madd(r0, r0, ZERO()), a->m_48, ZERO()); s = vec_add(s, vec_madd(vec_madd(r1, r1, ZERO()), b->m_48, ZERO())); const float inv = f / (kg.m_24 + hs(s)); ((float*)&j->m_0)[3] = inv; const float g = -p->m_32; const float x = g * i->m_16 * f, y = g * i->m_32 * f, z = g * i->m_48; ((float*)&j->m_16)[3] = z; J* k = *o; *o = k + 1; k->m_32[0] = x; k->m_32[1] = y; k->m_32[2] = f; ((u8*)k)[3] = 13;}
// as ._Z2f_PK2InPK2PrPP1J 00fe5938
