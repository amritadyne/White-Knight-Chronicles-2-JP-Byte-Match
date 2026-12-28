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

struct Sh : RO { u32 m_8; int m_c; }; struct Sp : Sh { float m_r; int p1, p2, p3; Sp(float r) __asm__("fn_00d93058"); virtual ~Sp() {} };
struct Msp : Sh { int m_n; int p[3]; hkV m_s[8]; };
struct Tr { hkV c0, c1, c2, t; hkV& g(int i) { return (&c0)[i]; } const hkV& g(int i) const { return (&c0)[i]; } Tr(const Tr& o) { const V4 a = o.g(0).q, b = o.g(1).q, c = o.g(2).q, d = o.g(3).q; g(0).q = a; g(1).q = b; g(2).q = c; g(3).q = d; } }; struct Sw { V4 c0, c1, r0, r1, cl; };
struct Mo { Tr t; Sw s; hkV d; float r, l, a; u8 x, y, z; };
struct Cd { const Sh* m_s; u32 m_k; const void* m_m; const Cd* m_p; Cd(const Cd* p, const void* m) { m_p = p; m_m = m; } const Mo* mo() const { return (const Mo*)m_m; } void set(const Sh* s, u32 k) { m_s = s; m_k = k; } };
struct In; struct CA; struct Mg; typedef CA* (*Fn)(const Cd&, const Cd&, const In&, Mg*);
struct Af { Fn f; int p[4]; };
struct Di : RO { int m_8; int pad[101]; u8 m_a[32][32]; u8 m_b[32][32]; Af m_f[64]; 
  CA* na_(const Cd& a, const Cd& b, const In& t, Mg* m) const;
  Fn fn(int a, int b, bool p) const { return m_f[p ? m_b[a][b] : m_a[a][b]].f; } };
struct In { const Di* m_d; int p[19]; int m_pr; CA* na(const Cd& a, const Cd& b, Mg* m) const { return m_d->fn(a.m_s->m_c, b.m_s->m_c, m_pr != 0)(a, b, *this, m); } };
inline CA* Di::na_(const Cd& a, const Cd& b, const In& t, Mg* m) const { return fn(a.m_s->m_c, b.m_s->m_c, t.m_pr != 0)(a, b, t, m); }
static inline CA* na0(const In& in, const Cd& a, const Cd& b, Mg* m) { return in.m_d->fn(a.m_s->m_c, b.m_s->m_c, in.m_pr != 0)(a, b, in, m); }
struct CA : RO { Mg* m_g; CA(Mg* g) : m_g(g) {} virtual ~CA() {} virtual void c0(); };
struct Kp { u32 k; CA* a; };
template <class T, int N> struct Ai : Ar<T> { T b[N]; Ai() { this->d = b; this->n = 0; this->c = 0x80000000 | N; } T& xu() { const int o = this->n; this->n = o + 1; return this->d[o]; } };
static inline void rot(hkV& o, const Tr& t, const hkV& v) { const V4 z = {0,0,0,0}; V4 r = vec_madd(vec_splat(v.q, 0), t.g(0).q, z); r = vec_madd(vec_splat(v.q, 1), t.g(1).q, r); o.q = vec_madd(vec_splat(v.q, 2), t.g(2).q, r); }
struct M : CA { Ai<Kp, 4> m_c; M(const Cd& a, const Cd& b, const In& in, Mg* g); virtual void c0(); };
extern const float g_r __asm__("lbl_x");
M::M(const Cd& a, const Cd& b, const In& in, Mg* g) : CA(g) {
  const Msp* const s = (const Msp*)a.m_s; const int n = s->m_n; m_c.rv(n);
  Sp sp(1.0f); Mo ms = *a.mo(); Cd nb(&a, &ms);
  for (int i = 0; i < n; i++) { hkV v; rot(v, ms.t, s->m_s[i]); const Mo* const m = a.mo();
    ms.t.t.q = vec_add(m->t.t.q, v.q); ms.s.c0 = vec_add(m->s.c0, v.q); ms.s.c1 = vec_add(m->s.c1, v.q);
    sp.m_r = ((const float*)&s->m_s[i])[3]; nb.set(&sp, i);
    Kp& k = m_c.xu(); CA* const c = in.na(nb, b, g); k.k = i; k.a = c; } }
// as ._ZN1MC1ERK2CdS2_RK2InP2Mg 00dc2200
