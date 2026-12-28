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
struct AB; void rsf(void* a, int n, int s) __asm__("fn_00c86700"); void rmf(void* a, int s) __asm__("fn_00c86620"); struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rsf(this, k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rmf(this, sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rmf(this, sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rmf(this, sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };
struct Aa { hkV a, b; }; struct Tr; extern const Tr g_id; extern V4 g_h;
static inline void mu2(hkV& d, const V4 a, const V4 b) { const V4 z = {0,0,0,0}; d.q = vec_madd(a, b, z); } static inline void mu3(hkV& d, const hkV& a, const hkV& b) { const V4 z = {0,0,0,0}; d.q = vec_madd(a.q, b.q, z); }
static inline V4 mu4(V4 a, V4 b) { V4 z; z = vec_xor(z, z); return vec_madd(a, b, z); } static inline V4 mu5(V4 a, V4 b) { return vec_madd(a, b, (V4){0,0,0,0}); }
static inline V4 mul_(V4 a, V4 b) { const V4 z = {0,0,0,0}; return vec_madd(a, b, z); }
struct Sh : RO { int m_8, m_12; Sh(int t) : m_8(0), m_12(t) {} virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void ab(const Tr& t, float tol, Aa& o) const; };

struct Ct { Ct() {} virtual ~Ct() {} virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const; virtual int s5(); virtual const Sh* get(u32 k, void* buf) const; };
struct Cl : Sh, Ct { u32 m_20; Cl(int a, int b) __asm__("fn_00d80e70"); virtual void q0(); virtual void q1(); virtual void q2(); virtual void q3(); virtual void q4(); virtual void q5(); virtual void q6(); virtual void q7(); virtual void q8(); };
void arf(void* d, int n, int st) __asm__("fn_00c920b8");
struct Ci { const Sh* m_0; u32 m_4; int m_8; int m_12; };
struct Li : Cl { Ar<Ci> m_24; u16 m_36, m_38; int p40[2]; hkV m_48, m_64; u32 m_80[8]; Li(const Sh* const* p, int n, int pol); void up() { Aa a; Ar<Ci>& L = m_24; L[0].m_0->ab(g_id, 0.0f, a); for (int i = 1; i < L.n; i++) { Aa b; L[i].m_0->ab(g_id, 0.0f, b); a.a.q = vec_min(a.a.q, b.a.q); a.b.q = vec_max(a.b.q, b.b.q); }
  { hkV s; s.q = vec_add(a.a.q, a.b.q); mu3(m_64, *(const hkV*)&g_h, s); } { hkV s; s.q = vec_sub(a.b.q, a.a.q); mu3(m_48, *(const hkV*)&g_h, s); } } void st(const Sh* const* p, int n, int pol) { m_24.ss(n); for (int i = 0; i < n; i++) { if (p[i]) { m_24[i].m_0 = p[i]; m_24[i].m_4 = 0; m_24[i].m_12 = n; m_24[i].m_8 = 0; } } if (pol == 1) { Ar<Ci>& L = m_24; arf(L.d, L.n, 16); }; up(); } };
Li::Li(const Sh* const* p, int n, int pol) : Cl(9, 0) { m_24.rv(4); st(p, n, pol); for (int i = 0; i < 8; i++) m_80[i] = (u32)-1; m_38 = 0; m_36 = 0; }
// as ._ZN2LiC1EPKPK2Shii 00d87da8
// as ._ZN2LiC2EPKPK2Shii 00d880c8
