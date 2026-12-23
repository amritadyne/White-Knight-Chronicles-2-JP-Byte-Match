// for: 104a720
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"
//BODY
struct Lc { char *cs, *ics, *mdp, *mg, *mts, *ns, *ps; char fd, ncs, nsp, nsg, pcs, psp, psg, ifd; };
extern "C" Lc* fn_00b90cf0(); extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv { int a, b; Cv() { a = fn_00b95b68(); b = fn_00b97b68(); } };
extern const char e0_@A[], e1_@A[], e2_@A[]; extern const char e3_@A[][4]; struct Li { Cv gc() const { return Cv(); } const Lc* gl() const { return fn_00b90cf0(); } };
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
static inline char* mk(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
static inline char* mk2(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; char* q = new char[n]; const char* s = p; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk3(const char* const& p, char*, const Cv& c) { const char* s = p; u32 n = fn_00b93984(s) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char* mk4(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; const char* s = p; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++s) *k = *s; return q; }
static inline char mc(char c, char*, const Cv&) { return c; }

struct Pt { char f[4]; }; static inline Cv mcv() { Cv c; return c; }
static inline void gv(Pt& f, @{char s, char c, char p@|char p, char c, char s@|unsigned char s, unsigned char c, unsigned char p@|u32 s, u32 c, u32 p@}, bool in) { @{const char* q; if (in || 2 < (u32)s || 1 < (u32)c || 4 < (u32)p) q = e2_@A; else q = e3_@A[(u32)p + (u32)c * 5 + (u32)s * 10];@|const char* q; if (!in && (u32)s <= 2 && (u32)c <= 1 && (u32)p <= 4) q = e3_@A[(u32)p + (u32)c * 5 + (u32)s * 10]; else q = e2_@A;@|const char* q = (in || 2 < (u32)s || 1 < (u32)c || 4 < (u32)p) ? e2_@A : e3_@A[(u32)p + (u32)c * 5 + (u32)s * 10];@|const char* q = (!in && (u32)s <= 2 && (u32)c <= 1 && (u32)p <= 4) ? e3_@A[(u32)p + (u32)c * 5 + (u32)s * 10] : e2_@A;@|const char* q = e2_@A; if (!in && (u32)s <= 2 && (u32)c <= 1 && (u32)p <= 4) q = e3_@A[(u32)p + (u32)c * 5 + (u32)s * 10];@|const char* q; if (in) q = e2_@A; else if (2 < (u32)s || 1 < (u32)c || 4 < (u32)p) q = e2_@A; else q = e3_@A[(u32)p + (u32)c * 5 + (u32)s * 10];@|const char* q; if (in || 2 < (u32)s || 1 < (u32)c || 4 < (u32)p) q = "$+xv"; else q = e3_@A[(u32)p + (u32)c * 5 + (u32)s * 10];@|const char* q = (in || 2 < (u32)s || 1 < (u32)c || 4 < (u32)p) ? "$+xv" : e3_@A[(u32)p + (u32)c * 5 + (u32)s * 10];@} fn_00b90ec8(f.f, q, 4); }
// as ._ZN11Mp_@A4initERK2Li @A
struct Mp_@A { void* v; u32 r; char* g; char dp, ks; char* cs; char* pl; char* mi; int fd; Pt pf, nf; bool in; Cv cv;
  void tidy() { if (g) fn_00bada44(g); if (cs) fn_00bada44(cs); if (pl) fn_00bada44(pl); if (mi) fn_00bada44(mi); } void init(const Li& l); };
void Mp_@A::init(const Li& l) {
  @{cv = Cv(); const Lc* p = l.gl();@|cv = l.gc(); const Lc* p = l.gl();@|const Lc* p; cv = l.gc(); p = l.gl();@|cv = mcv(); const Lc* p = l.gl();@|cv.a = fn_00b95b68(); cv.b = fn_00b97b68(); const Lc* p = l.gl();@}
//PERM{
  g = 0;
  cs = 0;
  pl = 0;
  mi = 0;
//}
  try { g = mk(p->mg, (char*)0, cv); cs = mk(in ? p->ics : p->cs, (char*)0, cv); pl = mk(@{4 < (u32)p->psg ? "" : p->ps@}/*4 < (u32)p->psg ? e0_@A : p->ps@|(u32)p->psg <= 4 ? p->ps : e0_@A*/, (char*)0, cv); mi = mk(@{4 < (u32)p->nsg ? "-" : p->ns@}/*4 < (u32)p->nsg ? e1_@A : p->ns@|(u32)p->nsg <= 4 ? p->ns : e1_@A*/, (char*)0, cv); } catch (...) { tidy(); throw; }
  dp = mc(p->mdp[0], 0, cv); ks = mc(p->mts[0], 0, cv);
  fd = in ? p->ifd : p->fd; if (fd < 0 || 127 <= fd) fd = 0;
  gv(pf, p->psp, p->pcs, p->psg, in); gv(nf, p->nsp, p->ncs, p->nsg, in);
}
