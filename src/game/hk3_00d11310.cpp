#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, u32 cls) __asm__("fn_00c8f930"); };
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

#undef TM
struct TN { void fst(void* p) __asm__("fn_00c90708"); void de(void* p, int n, u32 cls) __asm__("fn_00c8f930"); };
#define TM hkThreadMemory__s_threadMemoryInstance
#define TT ((TN*)TM)

struct Pm { void* d; int n; int h; Pm() __asm__("fn_00cb8350"); ~Pm(); }; struct Em {}; struct Sm { void* d; int n; int h; u32 q; Sm(Em t) __asm__("fn_01056a94"); ~Sm(); };
struct Ch { void* p; int n; u32 c; }; struct E8 { u32 a, b; };
struct Tr : RO { virtual void t0(); virtual RO* cl(); }; extern Tr* gTr;
template <class T> struct Rp { T* p; Rp() : p(0) {} void operator=(T* o) { if (o) o->addr(); if (p) p->remr(); p = o; } };
struct W0 : RO { virtual ~W0(); virtual void w0(); }; struct W : W0 { int m_8; void* m_12; Pm m_16; Sm m_28; Rp<RO> m_44; int m_48; Ar<void*> m_52; Ar<Ch> m_64; Ar<E8> m_76; Ar<u32> m_88; W(); virtual ~W(); };
W::W() : m_8(0), m_12(0), m_28(Em()), m_48(1) { m_44 = gTr->cl(); }
// as ._ZN1WC1Ev 00d11310
// as ._ZN1WC2Ev 00d11a78
