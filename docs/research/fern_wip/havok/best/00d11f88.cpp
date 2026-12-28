#include "wkc2.h"
template <class T_> struct Vw_ : T_ {}; template <class T_> static inline Vw_<T_>* vw_(T_* p) { return (Vw_<T_>*)p; }
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, u32 cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 27)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 22); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return vw_(this)->d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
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
struct Ob; struct Ti { const char* a; int b; void (*m_8)(void*); };
struct Pe { void* k; void* v; };
 struct Pb { Pe* m_d; int m_n; int m_h; bool ok(long i) const { return (int)i <= m_h; } }; struct Pm { Pe* m_d; int m_n; int m_h; ~Pm() __asm__("fn_00cb8e40"); void clr() __asm__("fn_00cb8300"); long fi() const { int i = 0; for (; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; } long nx(long j) const { int i = (int)j; for (++i; i <= m_h; i++) if ((int)m_d[i].k != -1) break; return i; } bool ok(long i) const { return (int)i <= m_h; } void* gk(long i) const { return m_d[(int)i].k; } void* gv(const long& i) const { return m_d[(int)i].v; } void nr(long& i) const { i = nx(i); } };
struct Sb { Pe* m_d; int m_n; int m_h; u32 g2(const void* k, u64 d) const __asm__("fn_01056a54"); void clr() __asm__("fn_01056b04"); ~Sb() __asm__("fn_01056ae4"); int sz() const { return m_n; } }; struct Sm : Sb { };
struct Ch { void* p; int n; u32 c; }; struct E8 { u32 a, b; };
template <class T> struct Rp { T* p; ~Rp() { if (p) p->remr(); p = 0; } };
struct W0 : RO { virtual ~W0() {} virtual void w0(); }; struct stub_W : W0 { int m_8; void* m_12; Pm m_16; Sm m_28; int m_40; Rp<RO> m_44; int m_48; Ar<void*> m_52; Ar<Ch> m_64; Ar<E8> m_76; Ar<E8> m_88; virtual ~stub_W();
 static void fa(TN* h, Ar<void*>& a) { for (int i = 0; i < a.n; i++) h->fst(a[i]); } static void fb(TN* h, Ar<Ch>& a) { for (int i = 0; i < vw_(&a)->n; i++) h->de(a[i].p, a[i].n, a[i].c); }
 void f1() { if (m_48 && m_28.sz() > 0) { for (unsigned long i = m_16.fi(); ((const Pb&)m_16).ok(i); i = m_16.nx(i)) { const Ti* const t = (const Ti*)m_28.g2(m_16.gv(i), 0); if (t && t->m_8) t->m_8(m_16.gk(i)); } } }
 void f2() { m_8 = 0; m_16.clr(); m_28.clr(); TN* const h = TT; fa(h, m_52); fb(h, m_64); } };
stub_W::~stub_W() { f1(); f2(); TT->fst(m_12); }


// as ._ZN6stub_WD0Ev 00d11f88
