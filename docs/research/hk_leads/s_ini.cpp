// for: 1042f04
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"
//BODY
struct Lc { char p[44]; char* a; char* b; char* c; char p2[8]; char* d; char* e; };
extern "C" Lc* fn_00b90cf0(); extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv { int a, b; Cv() { a = fn_00b95b68(); b = fn_00b97b68(); } };
struct Li { Cv gc() const { return Cv(); } const char* gr(const Lc* p) const { return p->b; } @{const char* gf() const { return fn_00b90cf0()->d; } const char* gt() const { return fn_00b90cf0()->e; }@|const char* gf() const { const char* r = fn_00b90cf0()->d; return r; } const char* gt() const { const char* r = fn_00b90cf0()->e; return r; }@} };
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
static inline char* mk(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
static inline char* mk2(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; char* q = new char[n]; const char* s = p; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk3(const char* const& p, char*, const Cv& c) { const char* s = p; u32 n = fn_00b93984(s) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk4(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; const char* s = p; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char mc(char c, char*, const Cv&) { return c; }
// as ._ZN11Np_@A4initEv @A
struct Np_@A { void* v; u32 r; char* m_8; char m_12, m_13; char* m_16; char* m_20;
  void tidy() { if (m_8) fn_00bada44(m_8); if (m_16) fn_00bada44(m_16); if (m_20) fn_00bada44(m_20); } void init(); void ini2(bool df); };
void Np_@A::init() {
  Li l; const char* s0; const Lc* p = fn_00b90cf0(); const bool df = false;
  
//PERM{
m_8 = 0;
m_16 = 0;
m_20 = 0;
//}

  try { m_8 = @{mk(p->b, (char*)0, Cv())@|mk(s0 = p->b, (char*)0, Cv())@|mk((s0 = p->b, s0), (char*)0, l.gc())@|mk(p->b, (char*)0, l.gc())@|mk2(p->b, (char*)0, Cv())@|mk3(p->b, (char*)0, Cv())@|mk4(p->b, (char*)0, Cv())@}; m_16 = mk(l.gf(), (char*)0, Cv()); m_20 = mk(l.gt(), (char*)0, Cv()); } catch (...) { tidy(); throw; }
  m_12 = mc(p->a[0], 0, Cv()); m_13 = mc(p->c[0], 0, Cv());
}
