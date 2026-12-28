// for: 104a720
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"

extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
//BODY
struct Lc_01031c64 { char *cs, *ics, *mdp, *mg, *mts, *ns, *ps; char fd, ncs, nsp, nsg, pcs, psp, psg, ifd; };
extern "C" Lc_01031c64* fn_00b90cf0(); extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv_01031c64 { void* a; int b; Cv_01031c64() { a = (void*)fn_00b95b68(); b = fn_00b97b68(); } };
extern const char e0_01031c64[], e1_01031c64[], e2_01031c64[]; extern const char e3_01031c64[][4]; struct Li_01031c64 { Cv_01031c64 gc() const { return Cv_01031c64(); } const Lc_01031c64* gl() const { return fn_00b90cf0(); } };
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
static inline char* mkc(const char* p, char*, const Cv_01031c64& c) { u32 n = sl_(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01031c64(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16* mk(const char* p, u16*, const Cv_01031c64& c) {
  u16 w; Mb s1; u32 cnt = sl_(p) + 1; u32 c1 = cnt; u32 wn; const char* p1 = p; int n; 
  wn = 0; for (; 0 < c1; c1 -= n, p1 += n, ++wn) { if ((n = m2w_01031c64(&w, p1, c1, &s1, c.a)) <= 0) break; } 
  ++wn; u16* q = new u16[wn]; u16* p2 = q; Mb s2; 
  for (; 0 < wn; --wn, p += n, ++p2) if ((n = m2w_01031c64(p2, p, cnt, &s2, c.a)) <= 0) break; 
  *p2 = 0;  return q;
}
static inline u16 mcw(char c, u16*, const Cv_01031c64& v) { u16 w = 0; Mb s; m2w_01031c64(&w, &c, 1, &s, v.a); return w; }
struct Pt_01031c64 { char f[4]; }; static inline Cv_01031c64 mcv() { Cv_01031c64 c; return c; }
static inline void gv(Pt_01031c64& f, u32 s, u32 c, u32 p, bool in) { const char* q; if (in || 2 < (u32)s || 1 < (u32)c || 4 < (u32)p) q = "$+xv"; else q = e3_01031c64[(u32)p + (u32)c * 5 + (u32)s * 10]; fn_00b90ec8(f.f, q, 4); }
struct Mp_01031c64 { void* v; u32 r; char* g; u16 dp, ks; u16* cs; u16* pl; u16* mi; int fd; Pt_01031c64 pf, nf; bool in; Cv_01031c64 cv;
  void tidy() { if (g) fn_00bada44(g); if (cs) fn_00bada44(cs); if (pl) fn_00bada44(pl); if (mi) fn_00bada44(mi); } void init(const Li_01031c64& l); };
void Mp_01031c64::init(const Li_01031c64& l) {
  cv = Cv_01031c64(); const Lc_01031c64* p = l.gl();
g = 0; cs = 0; pl = 0; mi = 0;
  try { g = mkc(p->mg, (char*)0, cv); cs = mk(in ? p->ics : p->cs, (u16*)0, cv); pl = mk(4 < (u32)p->psg ? "" : p->ps, (u16*)0, cv); mi = mk(4 < (u32)p->nsg ? "-" : p->ns, (u16*)0, cv); } catch (...) { tidy(); throw; }
  dp = mcw(p->mdp[0], 0, cv); ks = mcw(p->mts[0], 0, cv);
  fd = in ? p->ifd : p->fd; if (fd < 0 || 127 <= fd) fd = 0;
  gv(pf, p->psp, p->pcs, p->psg, in); gv(nf, p->nsp, p->ncs, p->nsg, in);
}
// as ._ZN11Mp_01031c644initERK11Li_01031c64 01031c64
