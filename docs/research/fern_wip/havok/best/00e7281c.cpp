#include "wkc2.h"
template <class T_> struct Vw_ : T_ {}; template <class T_> static inline Vw_<T_>* vw_(T_* p) { return (Vw_<T_>*)p; }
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

struct Hv { V4 q; Hv() {} Hv(const Hv& o) : q(o.q) {} Hv(V4 v) : q(v) {} void operator=(const Hv& o) { q = o.q; } float& operator()(int i) { return ((float*)&q)[i]; } void set(float a, float b, float c, float d) { union { V4 v; float r[4]; } t; t.r[0] = a; t.r[1] = b; t.r[2] = c; t.r[3] = d; q = t.v; } };
struct Sc { int a0, m_4, m_8, m_12; Ar<Hv> m_16; Ar<int> m_28; int av(Hv q) { const int i = m_16.n; m_16.pb(q); return i; } void oi(int k) { m_28.pb(k); } };
struct CK { u32 a; Sc* m_s; int f(u8 id, float w); int o(int k) { const int i = m_s->m_28.n; vw_(this)->m_s->m_28.pb(k); return i; } int v(Hv q) { const int i = m_s->m_16.n; m_s->m_16.pb(q); return i; } void st(int a, int b, int c) { Sc* const s = m_s; s->m_4 += a; s->m_8 += b; s->m_12 += c; } };
int CK::f(u8 id, float w) { o(21); o(id); union { V4 v; float r[4]; } t; t.r[0] = w; t.r[3] = 0.0f; t.r[2] = 0.0f; t.r[1] = 0.0f; t.r[1] = 0.0f; t.r[2] = 0.0f; const int ix = m_s->m_16.n; t.r[3] = 0.0f; m_s->m_16.pb(Hv(t.v)); st(64, 1, 2); return ix; }
// as ._ZN2CK1fEhf 00e7281c
