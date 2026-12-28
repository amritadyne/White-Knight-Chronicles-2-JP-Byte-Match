#include "wkc2.h"
#include "wkc2_xstring.h"
extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
struct Lc_01032698 { char p[44]; char* a; char* b; char* c; char p2[8]; char* d; char* e; };
extern "C" Lc_01032698* fn_00b90cf0();
extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv_01032698 { void* a; int b; }; static inline Cv_01032698 mcv() { Cv_01032698 c; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
struct Mb { void* a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01032698(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16* mk(const char* p, u16*, const Cv_01032698& c) {
  u16 w; Mb s1; u32 cnt = sl_(p) + 1; u32 c1 = cnt; u32 wn; const char* p1 = p; int n; 
  wn = 0; for (; 0 < c1; c1 -= n, p1 += n, ++wn) { if ((n = m2w_01032698(&w, p1, c1, &s1, c.a)) <= 0) break; } 
  ++wn; u16* q = new u16[wn]; u16* p2 = q; Mb s2; 
  for (; 0 < wn; --wn, p += n, ++p2) if ((n = m2w_01032698(p2, p, cnt, &s2, c.a)) <= 0) break; 
  *p2 = 0;  return q;
}
static inline u16 mcw(char c, u16*, const Cv_01032698& v) { u16 w = 0; Mb s; m2w_01032698(&w, &c, 1, &s, v.a); return w; }
struct Li_01032698 { const char* gf() const { return fn_00b90cf0()->d; } const char* gt() const { return fn_00b90cf0()->e; } };
struct Np_01032698 { void* v; u32 r; char* m_8; u16 m_12, m_14; u16* m_16; u16* m_20;
  void tidy() { if (m_8) fn_00bada44(m_8); if (m_16) fn_00bada44(m_16); if (m_20) fn_00bada44(m_20); } void init(); };
static inline char* mkc(const char* p, char*, const Cv_01032698& c) { u32 n = sl_(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
void Np_01032698::init() {
  Li_01032698 l; const Lc_01032698* p = fn_00b90cf0();
  m_8 = 0; m_16 = 0; m_20 = 0;
  try { m_8 = mkc(p->b, (char*)0, mcv()); m_16 = mk(l.gf(), (u16*)0, mcv()); m_20 = mk(l.gt(), (u16*)0, mcv()); } catch (...) { tidy(); throw; }
  m_12 = mcw(p->a[0], 0, mcv()); m_14 = mcw(p->c[0], 0, mcv());
}
// as ._ZN11Np_010326984initEv 01032698
