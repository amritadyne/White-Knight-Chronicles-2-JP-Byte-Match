#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct hkBool { char m_bool; hkBool() {} hkBool(bool b) { m_bool = b; } operator bool() const { return m_bool != 0; } };
struct TM_ { void* al(int n, int cls) __asm__("fn_00c8f588"); void de(void* p, int n, int cls) __asm__("fn_00c8f930"); };
extern __thread TM_* hkThreadMemory__s_threadMemoryInstance;
#define TM hkThreadMemory__s_threadMemoryInstance
struct BO { BO() {} virtual ~BO() {} virtual void fv(); };
struct RO : BO { u16 m_mem; s16 m_ref; RO() : m_ref(1) {} virtual ~RO() {} virtual void cs(void*, const void*) const;
  void* operator new(__SIZE_TYPE__ n) { RO* b = static_cast<RO*>(TM->al(n, 49)); b->m_mem = (u16)n; return b; }
  void operator delete(void* p) { RO* b = static_cast<RO*>(p); TM->de(p, b->m_mem, 49); }
  void addr() const __asm__("fn_00c91ca4"); void remr() const __asm__("fn_00c922e8"); };
struct AB { void rm(int s) __asm__("fn_00c86620"); void rs(int n, int s) __asm__("fn_00c86700"); };
template <class T> struct Ar : AB { T* d; int n; int c;
  Ar() : d(0), n(0), c(0x80000000) {} ~Ar() { if (c >= 0) TM->de(d, (c & 0x3fffffff) * sizeof(T), 24); }
  static void cpy(T* d, const T* s, int n) { for (int i = 0; i < n; i++) d[i] = s[i]; }
  Ar& operator=(const Ar& o) { if (cap() < o.n) { if (c >= 0) TM->de(d, cap() * sizeof(T), 24); d = (T*)TM->al(o.n * sizeof(T), 24); c = o.n | (c & 0x40000000); } n = o.n; cpy(d, o.d, n); return *this; }
  int cap() const { return c & 0x3fffffff; }
  T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; } int size() const { return n; }
  void rv(int k) { const int o = cap(); if (o < k) { int c2 = 2 * o; rs(k < c2 ? c2 : k, sizeof(T)); } }
  void ss(int k) { rv(k); n = k; }
  T& ex() { if (n == cap()) rm(sizeof(T)); return d[n++]; }
  T& ex2() { if (n == cap()) rm(sizeof(T)); T& r = d[n]; n++; return r; }
  void pb(const T& t) { if (n == cap()) rm(sizeof(T)); d[n++] = t; }
};
struct hkV { V4 q; void zero() { const V4 z = {0,0,0,0}; q = z; } };

struct Pt { u32 a, b; u64 c; }; struct Sk; struct Tr { hkV a[4]; };
struct Cb { const Sk* m_0; char p[24]; u32 m_28; const Sk* sh() const { return m_0; } u32 fi() const { return m_28; } };
struct Sq; struct Ph : RO { u32 m_8, m_12; Cb m_16; char p48[72]; Ar<Pt> m_120; int m_132; Ar<RO*> m_136, m_148; Tr m_160; Ph(const Sk* s, const Tr& t) __asm__("fn_00e03348"); const Ph* me() const { return this; } void dc6(Sq* o) const; void dc7(Ph* const& o) const { o->m_136 = m_136; o->m_148 = m_148; } const Ar<RO*>& a1() const { return m_136; } const Ar<RO*>& a2() const { return m_148; } Ar<RO*>& a1() { return m_136; } Ar<RO*>& a2() { return m_148; } const Ar<Pt>& a3() const { return m_120; } Ar<Pt>& a3() { return m_120; } const Cb* co() const { return &m_16; } const Tr& tr() const { return m_160; }
 void dc(const Ph& o) { m_136 = o.m_136; m_148 = o.m_148; } void dc2(const Ph* o) { m_136 = o->m_136; m_148 = o->m_148; m_120 = o->m_120; } void dc4(const Ph* o) { m_136 = o->m_136; m_148 = o->m_148; }
 void dc3(Ph* o) const { o->m_136 = m_136; o->m_148 = m_148; o->m_120 = m_120; } void dc5(Ph* o) const { o->m_136 = m_136; o->m_148 = m_148; }
 void wo(const Ph& o) { m_120 = o.m_120; } void wo2(const Ph* o) { m_120 = o->m_120; } void wo3(Ph* o) const { o->m_120 = m_120; } virtual ~Ph() {} };
struct Sq : Ph { char p224[112]; Ar<u32> m_336; hkBool m_348; Sq(const Sk* s, const Tr& t, u32 f) : Ph(s, t), m_348(false) { m_16.m_28 = f; } virtual ~Sq(); Ph* cl() const; };
inline void Ph::dc6(Sq* o) const { o->m_136 = m_136; o->m_148 = m_148; }
Ph* Sq::cl() const { const Cb* c = co(); const Sk* s = c->m_0; const u32 f = c->m_28; Sq* p = new Sq(s, tr(), f); dc6(p); p->m_120 = m_120; return p; }
// as ._ZNK2Sq2clEv 00e6bb40
