#include "wkc2.h"
template <class T_> static inline T_& ix_(T_* p, int i) { p += i; return *p; } template <class T_> static inline T_& ixl_(T_* p, long i) { T_* q = p; q += i; return *q; }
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
typedef vector unsigned int U4; typedef vector unsigned char B4; typedef vector int I4;
static inline V4 ZERO() { const V4 z = {0,0,0,0}; return z; }
extern const B4 pa, pb; extern const U4 sg; extern const U4 mk[]; extern const V4 kh;
struct W; union UF { V4 q; float f[4]; int i[4]; };
static inline float fst(V4 e) { UF u; u.q = e; return u.f[0]; }
static inline V4 sp(float f) { UF u; u.f[0] = f; return vec_splat(u.q, 0); }
static inline V4 hsum(V4 d) { V4 e = vec_add(d, vec_sld(d, d, 8)); return vec_add(e, vec_sld(d, d, 4)); }
struct W { V4 q; W() {} W(const W& o) : q(o.q) {} W& operator=(const W& o) { q = o.q; return *this; }
 inline void zero() { q = ZERO(); } inline void sub(const W& a, const W& b) { q = vec_sub(a.q, b.q); } inline void add(const W& a, const W& b) { q = vec_add(a.q, b.q); }
 inline void mul4(const W& a, const W& b) { q = vec_madd(a.q, b.q, ZERO()); } inline void mul(const W& a, float f) { q = vec_madd(a.q, sp(f), ZERO()); }
 inline void crs(const W& a, const W& b) { q = vec_nmsub(vec_perm(a.q, a.q, pb), vec_perm(b.q, b.q, pa), vec_madd(vec_perm(a.q, a.q, pa), vec_perm(b.q, b.q, pb), ZERO())); }
 inline float dot3(const W& b) const { return fst(hsum(vec_madd(q, b.q, ZERO()))); } inline float len2() const { return dot3(*this); } inline float& at(int i) { return ((float*)&q)[i]; } inline const float& at(int i) const { return ((const float*)&q)[i]; }
 inline bool eq3(const W& b, float t) const { const V4 d = vec_andc(vec_sub(q, b.q), (V4)sg); U4 m = (U4)vec_cmpge(sp(t), d); m = vec_or(mk[14], m); return vec_all_eq(m, (U4)vec_splat_s32(-1)); } };
struct M3 { W a, b, c; inline W& col(int i) { return (&a)[i]; } inline const W& col(int i) const { return (&a)[i]; } };
struct Ov; struct Of { char p[8]; Ov* m_8; }; struct Ov { virtual void V00(); virtual void V01(); virtual void V02(); virtual void V03(); virtual void V04(); virtual void V05(); virtual void V06(); virtual void V07(); virtual void V08(); virtual int ty(); char p[168]; int m_172; }; struct Sh { char p[12]; Ov* m_12; }; struct Ls { char p[16]; int m_16; }; struct Hd { char p[20]; Sh** m_20; char q[8]; int* m_32; char r[8]; Ls* m_44; void f(); };
extern "C" void stub_a(Ov*, Sh*, int) asm(".fn_01057534"); extern "C" void stub_b(Ov*, Sh*, int) asm(".fn_01057544"); extern "C" void stub_c(Ov*, void*) asm(".fn_01057554"); extern char gs[];
void Hd::f() { const int n = m_44->m_16; for (int i = 0; i < n; i++) { const int k = ix_(m_32, i) - 1; if (k < 0) continue; Sh* s = m_20[k]; if (!s) continue; Ov* o = s->m_12; if (!o) continue; switch (o->ty()) { case 2: stub_a(o, s, 1); o->m_172 = 0; break; case 7: stub_b(o, s, 1); stub_c(o, gs); break; } } }
// as ._ZN2Hd1fEv 00fc50d0
