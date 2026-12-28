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

struct Aa { hkV a, b; }; struct Tr; extern const Tr g_id;
struct Sh : RO { int m_8, m_12; virtual void s4(); virtual void s5(); virtual void s6(); virtual void s7(); virtual void ab(const Tr& t, float tol, Aa& o) const; };
struct Ct { Ct() {} virtual ~Ct() {} virtual int num() const; virtual u32 first() const; virtual u32 next(u32 k) const = 0; virtual int s5(); virtual const Sh* get(u32 k, void* buf) const = 0; };
struct Mo { void bd(const Aa& a, const Ct& c) __asm__("fn_00ec8b80"); };
struct CX : RO, Ct { Ar<u32> m_12; const Ar<u32>* m_24; CX(Mo* m, const Ct* c, const Ar<u32>& k); virtual u32 next(u32 k) const; virtual const Sh* get(u32 k, void* buf) const; };
static inline V4 mn(V4 a, V4 b) { return vec_min(a, b); }
CX::CX(Mo* m, const Ct* c, const Ar<u32>& k) { if (k.n == 0) return; char buf[256] __attribute__((aligned(16))); Aa a; const Sh* s = c->get(k[0], buf); s->ab(g_id, 0.0f, a);
  for (int i = 1; i < k.n; i++) { Aa b; const Sh* s2 = c->get(k[i], buf); s2->ab(g_id, 0.0f, b); a.a.q = vec_min(a.a.q, b.a.q); a.b.q = vec_max(a.b.q, b.b.q); }
  m_24 = &k; m->bd(a, *this); m_24 = 0; }
// as ._ZN2CXC1EP2MoPK2CtRK2ArIjE 00dda438
// as ._ZN2CXC2EP2MoPK2CtRK2ArIjE 00dda698
