// for: 104a720
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"

extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
//BODY
struct Lc_0104a720 { char *cs, *ics, *mdp, *mg, *mts, *ns, *ps; char fd, ncs, nsp, nsg, pcs, psp, psg, ifd; };
extern "C" Lc_0104a720* fn_00b90cf0(); extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv_0104a720 { int a, b; Cv_0104a720() { a = fn_00b95b68(); b = fn_00b97b68(); } };
extern const char e0_0104a720[], e1_0104a720[], e2_0104a720[]; extern const char e3_0104a720[][4]; struct Li_0104a720 { Cv_0104a720 gc() const { return Cv_0104a720(); } const Lc_0104a720* gl() const { return fn_00b90cf0(); } };
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
static inline char* mk(const char* p, char*, const Cv_0104a720& c) { u32 n = sl_(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
static inline char* mk2(const char* p, char*, const Cv_0104a720& c) { u32 n = sl_(p) + 1; char* q = new char[n]; const char* s = p; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk3(const char* const& p, char*, const Cv_0104a720& c) { const char* s = p; u32 n = sl_(s) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk4(const char* p, char*, const Cv_0104a720& c) { u32 n = sl_(p) + 1; const char* s = p; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char mc(char c, char*, const Cv_0104a720&) { return c; }

struct Pt_0104a720 { char f[4]; }; static inline Cv_0104a720 mcv() { Cv_0104a720 c; return c; }
static inline void gv(Pt_0104a720& f, u32 s, u32 c, u32 p, bool in) { const char* q; if (in || 2 < (u32)s || 1 < (u32)c || 4 < (u32)p) q = "$+xv"; else q = e3_0104a720[(u32)p + (u32)c * 5 + (u32)s * 10]; fn_00b90ec8(f.f, q, 4); }
// as ._ZN11Mp_0104a7204initERK2Li 0104a720
struct Mp_0104a720 { void* v; u32 r; char* g; char dp, ks; char* cs; char* pl; char* mi; int fd; Pt_0104a720 pf, nf; bool in; Cv_0104a720 cv;
  void tidy() { if (g) fn_00bada44(g); if (cs) fn_00bada44(cs); if (pl) fn_00bada44(pl); if (mi) fn_00bada44(mi); } void init(const Li_0104a720& l); };
void Mp_0104a720::init(const Li_0104a720& l) {
  cv = Cv_0104a720(); const Lc_0104a720* p = l.gl();
g = 0;
  cs = 0;
  pl = 0;
  mi = 0;
  try { g = mk(p->mg, (char*)0, cv); cs = mk(in ? p->ics : p->cs, (char*)0, cv); pl = mk(4 < (u32)p->psg ? "" : p->ps/*4 < (u32)p->psg ? e0_0104a720 : p->ps@|(u32)p->psg <= 4 ? p->ps : e0_0104a720*/, (char*)0, cv); mi = mk(4 < (u32)p->nsg ? "-" : p->ns/*4 < (u32)p->nsg ? e1_0104a720 : p->ns@|(u32)p->nsg <= 4 ? p->ns : e1_0104a720*/, (char*)0, cv); } catch (...) { tidy(); throw; }
  dp = mc(p->mdp[0], 0, cv); ks = mc(p->mts[0], 0, cv);
  fd = in ? p->ifd : p->fd; if (fd < 0 || 127 <= fd) fd = 0;
  gv(pf, p->psp, p->pcs, p->psg, in); gv(nf, p->nsp, p->ncs, p->nsg, in);
}
// as ._ZN11Mp_0104a7204initERK11Li_0104a720 0104a720
