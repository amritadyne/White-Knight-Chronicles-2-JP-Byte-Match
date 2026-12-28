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
  void ex3() { if (cap() == n) rm(sizeof(T)); n++; } void ex4() { if (n == cap()) rm(sizeof(T)); n++; }
  void e5() { ss5(n + 1); } void ss5(int k) { if (cap() < k) rm(sizeof(T)); n = k; } int e6() { if (cap() == n) rm(sizeof(T)); return n++; } int e7() { const int k = n; if (cap() == k) rm(sizeof(T)); n = n + 1; return k; }
  T* e8() { if (cap() == n) rm(sizeof(T)); T* p = d + n; n++; return p; } void e9() { if (cap() == n) rm(sizeof(T)); const int z = n; n = z + 1; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

typedef void* K; struct Et { K m_0; }; struct Sl { Et* e; int nx; void st(Et* a, int b) { e = a; nx = b; } void st2(Et* a, int b) { nx = b; e = a; } }; static inline Sl mks(Et* e, int f) { Sl z; z.e = e; z.nx = f; return z; } struct KV { u32 k, v; };
struct Mp { KV* d; int n; int hm; int get(K k, int df) const { return g_((u32)k, df); } int g_(u32 k, u32 def) const __asm__("fn_00cb88d8"); int fnd(K k) const { return f_((u32)k); } int f_(u32 k) const __asm__("fn_00cb8954"); void ins(K k, int v) { i_((unsigned long)k, v); } void i_(unsigned long k, unsigned long v) __asm__("fn_00cb92e4"); void sv(int i, int v) { d[i].v = v; } int gv(int i) const { return d[i].v; } };
struct MM { Ar<Sl> m_0; Mp m_12; int m_24; 
 Et* gw(int i) const { return m_0[i].e; } int gf(K k) const { return m_12.get(k, -1); } int nx(int i) const { return m_0[i].nx; } Et* const& gv(int i) const { return m_0[i].e; } int fi(K k, const Et* e) const { int i = m_12.get(k, -1); while (i != -1) { if (m_0[i].e == e) break; i = m_0[i].nx; } return i; } int fi2(K k, const Et* e) const { for (int i = m_12.get(k, -1); i != -1; i = m_0[i].nx) if (m_0[i].e == e) return i; return -1; } int fi3(K k, const Et* e) const { int i = m_12.get(k, -1); while (i != -1 && m_0[i].e != e) i = m_0[i].nx; return i; }
 int al() { if (m_24 == -1) { return m_0.e7(); } const int k = m_24; m_24 = m_0[k].nx; return k; }
 void add(const K& k, Et* const& e) { const int f = m_12.get(k, -1); const int i = al(); m_0[i].st(e, f); m_12.ins(k, i); }
 void rem(int i, K k) { const int x = m_0[i].nx; int f; if (x != -1) { m_0[i] = m_0[x]; f = x; } else { const int it = m_12.fnd(k); const int j = m_12.gv(it); if (i == j) { m_12.sv(it, x); f = i; } else { const int y = m_0[j].nx; if (i == y) { m_0[j].nx = x; f = i; } else { m_12.sv(it, y); m_0[i].e = m_0[j].e; f = j; } } } m_0[f].nx = m_24; m_24 = f; } bool g2(K k, Et* e) { const K o = e->m_0; if (o) { for (int i = gf(o); i != -1; i = nx(i)) if (gv(i) == e) { if (o == k) return false; rem(i, o); break; } } if (k) add(k, e); return true; } void g3(K k, Et* e) { const K o = e->m_0; if (o) { for (int i = gf(o); i != -1; i = nx(i)) if (gv(i) == e) { if (o == k) return; rem(i, o); break; } } if (k) add(k, e); e->m_0 = k; }
 bool g4(K o, K k, Et* e) { for (int i = gf(o); i != -1; i = nx(i)) if (gv(i) == e) { if (o == k) return false; rem(i, o); break; } return true; } };
struct Ow { char p[20]; MM m_20; void st(K k, Et* e); };
void Ow::st(K k, Et* e) { const K o = e->m_0; if (o) { for (int i = m_20.gf(o); i != -1; i = m_20.nx(i)) if (e == m_20.gv(i)) { if (o == k) return; m_20.rem(i, o); break; } }
  if (k) { m_20.add(k, e); } e->m_0 = k; }
// as ._ZN2Ow2stEPvP2Et 00cdb170
