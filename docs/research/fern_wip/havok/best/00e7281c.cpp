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
extern "C" void rmf(void*, int) __asm__("fn_00c86620");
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

struct Hv { union { V4 q; float f[4]; struct { float x, y, z, w; }; }; Hv() {} Hv(const Hv& o) : q(o.q) {} Hv(V4 v) : q(v) {} void operator=(const Hv& o) { q = o.q; } void set(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } Hv(float a, float b, float c, float d) { x = a; y = b; z = c; w = d; } Hv(float a, float b, float c) { x = a; y = b; z = c; w = 0.0f; } };
struct Sc { int a0, m_4, m_8, m_12; Ar<Hv> m_16; Ar<int> m_28; void st(int a, int b, int c) { m_4 += a; m_8 += b; m_12 += c; } };
struct CK { u32 a; Sc* m_s; int f(u8 id, float w); void o(int k) { m_s->m_28.pb(k); } int v(const Hv& q) { const int i = m_s->m_16.n; m_s->m_16.pb(q); return i; } int v2(Hv q) { const int i = m_s->m_16.n; m_s->m_16.pb(q); return i; } int v3(const Hv& q) { Ar<Hv>& a = m_s->m_16; const int i = a.n; a.pb(q); return i; } int v4(const Hv& q) { const int i = m_s->m_16.n; V4 l = q.q; m_s->m_16.pb(l); return i; } void st(int a, int b, int c) { m_s->st(a, b, c); } int gn() const { return m_s->m_16.n; } int gn2() { return m_s->m_16.size(); } void pv(Hv q) { m_s->m_16.pb(q); } void pw(const Hv& q) { m_s->m_16.pb(q); } int v5(Hv q) { Sc* const s = m_s; const int i = s->m_16.n; s->m_16.pb(q); return i; } int v6(Hv q) { Ar<Hv>& a = m_s->m_16; const int i = a.n; a.pb(q); return i; } int v7(Hv q) { m_s->m_16.pb(q); return m_s->m_16.n - 1; } int v8(Hv q) { const int i = gv(m_s); m_s->m_16.pb(q); return i; } static int gv(const Sc* s) { return s->m_16.n; } };
int CK::f(u8 id, float w) { o(21); o(id); Hv r; r.set(w, 0.0f, 0.0f, 0.0f); const int ix = gn(); pv(r); st(64, 1, 2); return ix; }
// as ._ZN2CK1fEhf 00e7281c
