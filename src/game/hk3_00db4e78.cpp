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
  Ar(T* p, int m, int k) : d(p), n(m), c(0x80000000 | k) {} T& eu() { return d[n++]; } T& eu2() { T& r = d[n]; n++; return r; } int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

template <class T, int N> struct Ai : Ar<T> { T st[N]; Ai() : Ar<T>(st, 0, N) {} };
struct Ct { virtual ~Ct(); virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const; virtual int s5(); virtual const struct Sh* get(u32 k, void* buf) const; };
struct Sh : RO { int m_8; int m_12; virtual void s4(); virtual const Ct* cont() const; };
struct Cb { const Sh* m_0; u32 m_4; const void* m_8; const Cb* m_12; Cb(const Cb* p) : m_8(p->m_8), m_12(p) {} };
struct Fi { virtual ~Fi(); virtual void s2(); virtual void s3(); virtual void s4(); virtual hkBool en(const struct In& i, const Cb& a, const Cb& b, const Ct& c, u32 k) const; };
struct Ag : RO { void* m_8; Ag(void* m) : m_8(m) {} virtual ~Ag() {} virtual void a4(); };
struct Ds { typedef Ag* (*CF)(const Cb& a, const Cb& b, const In& i, void* m); struct R { CF f; int x[4]; }; char p[416]; u8 t0[32][32]; u8 t1[32][32]; R r[64]; 
  int ix(int a, int b, int s) const { return s ? t1[a][b] : t0[a][b]; } CF cf(int a, int b, int s) const { return r[ix(a, b, s)].f; } };
struct In { Ds* m_0; char p[44]; const Fi* m_48; char q[28]; int m_80; };
struct Pr { u32 m_0; Ag* m_4; };
struct Oa : Ag { Ai<Pr, 4> m_12; Oa(const Cb& a, const Cb& b, const In& i, void* m); virtual ~Oa(); };
Oa::Oa(const Cb& a, const Cb& b, const In& i, void* m) : Ag(m) {
  Cb w(&a); const Ct* c = a.m_0->cont(); m_12.rv(c->num());
  for (u32 k = c->first(); k != (u32)-1; k = c->next(k)) {
    char buf[256] __attribute__((aligned(16)));
    w.m_0 = c->get(k, buf); w.m_4 = k;
    if (i.m_48->en(i, b, a, *c, k)) {
      Pr& e = m_12.eu(); Ag* g = i.m_0->cf(w.m_0->m_12, b.m_0->m_12, i.m_80)(w, b, i, m); e.m_4 = g; e.m_0 = k;
    }
  }
}
// as ._ZN2OaC1ERK2CbS2_RK2InPv 00db4e78
// as ._ZN2OaC2ERK2CbS2_RK2InPv 00db51d0
