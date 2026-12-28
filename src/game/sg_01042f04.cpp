// for: 1042f04
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"
//BODY
struct Lc_01042f04 { char p[44]; char* a; char* b; char* c; char p2[8]; char* d; char* e; };
extern "C" Lc_01042f04* fn_00b90cf0(); extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
struct Cv_01042f04 { int a, b; Cv_01042f04() { a = fn_00b95b68(); b = fn_00b97b68(); } };
struct Li_01042f04 { Cv_01042f04 gc() const { return Cv_01042f04(); } const char* gr(const Lc_01042f04* p) const { return p->b; } const char* gf() const { return fn_00b90cf0()->d; } const char* gt() const { return fn_00b90cf0()->e; } };
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
static inline char* mk(const char* p, char*, const Cv_01042f04& c) { u32 n = sl_(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
static inline char* mk2(const char* p, char*, const Cv_01042f04& c) { u32 n = sl_(p) + 1; char* q = new char[n]; const char* s = p; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk3(const char* const& p, char*, const Cv_01042f04& c) { const char* s = p; u32 n = sl_(s) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk4(const char* p, char*, const Cv_01042f04& c) { u32 n = sl_(p) + 1; const char* s = p; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char mc(char c, char*, const Cv_01042f04&) { return c; }
// as ._ZN11Np_01042f044initEv 01042f04
struct Np_01042f04 { void* v; u32 r; char* m_8; char m_12, m_13; char* m_16; char* m_20;
  void tidy() { if (m_8) fn_00bada44(m_8); if (m_16) fn_00bada44(m_16); if (m_20) fn_00bada44(m_20); } void init(); void ini2(bool df); };
void Np_01042f04::init() {
  Li_01042f04 l; const char* s0; const Lc_01042f04* p = fn_00b90cf0(); const bool df = false;
  
m_8 = 0;
m_16 = 0;
m_20 = 0;

  try { m_8 = mk(p->b, (char*)0, Cv_01042f04()); m_16 = mk(l.gf(), (char*)0, Cv_01042f04()); m_20 = mk(l.gt(), (char*)0, Cv_01042f04()); } catch (...) { tidy(); throw; }
  m_12 = mc(p->a[0], 0, Cv_01042f04()); m_13 = mc(p->c[0], 0, Cv_01042f04());
}
// as ._ZN11Np_01042f044initEv 01042f04
