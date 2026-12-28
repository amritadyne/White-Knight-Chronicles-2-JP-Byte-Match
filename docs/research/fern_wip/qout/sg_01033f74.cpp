// for: 104a720
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"

extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
//BODY
struct Lc_01033f74 { char *cs, *ics, *mdp, *mg, *mts, *ns, *ps; char fd, ncs, nsp, nsg, pcs, psp, psg, ifd; };
extern "C" Lc_01033f74* fn_00b90cf0() throw(); extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Nc {}; struct Cv_01033f74 { void* a; int b; Cv_01033f74(Nc) {} Cv_01033f74() { a = (void*)fn_00b95b68(); b = fn_00b97b68(); } }; static inline Cv_01033f74 mcvv() { return Cv_01033f74(); }
extern const char e0_01033f74[], e1_01033f74[], e2_01033f74[]; extern const char e3_01033f74[][4]; struct Li_01033f74 { char q[144]; Li_01033f74(const char* s) __asm__("fn_00bb247c"); ~Li_01033f74() __asm__("fn_00bb0f00"); Cv_01033f74 gc() const { return mcvv(); } const Lc_01033f74* gl() const { return fn_00b90cf0(); } };
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
static inline char* mkc(const char* p, char*, const Cv_01033f74& c) { u32 n = sl_(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01033f74(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16* mk(const char* p, u16*, const Cv_01033f74& c) {
  u16 w; Mb s1; u32 cnt = sl_(p) + 1; u32 c1 = cnt; u32 wn; const char* p1 = p; int n; 
  wn = 0; for (; 0 < c1; c1 -= n, p1 += n, ++wn) { if ((n = m2w_01033f74(&w, p1, c1, &s1, c.a)) <= 0) break; } 
  ++wn; u16* q = new u16[wn]; u16* p2 = q; Mb s2; 
  for (; 0 < wn; --wn, p += n, ++p2) if ((n = m2w_01033f74(p2, p, cnt, &s2, c.a)) <= 0) break; 
  *p2 = 0;  return q;
}
static inline u16 mcw(char c, u16*, const Cv_01033f74& v) { u16 w = 0; Mb s; m2w_01033f74(&w, &c, 1, &s, v.a); return w; }
struct Pt_01033f74 { char f[4]; }; 
static inline void gv(Pt_01033f74& f, u32 s, u32 c, u32 p, bool in) { const char* q; if (in || 2 < (u32)s || 1 < (u32)c || 4 < (u32)p) q = "$+xv"; else q = e3_01033f74[(u32)p + (u32)c * 5 + (u32)s * 10]; fn_00b90ec8(f.f, q, 4); }
struct Fb_01033f74 { u32 m_4; Fb_01033f74(u32 r) : m_4(r) {} virtual ~Fb_01033f74() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
struct Mb0_01033f74 : Fb_01033f74 { Mb0_01033f74(u32 r) : Fb_01033f74(r) {} virtual ~Mb0_01033f74() {} };
struct Mp_01033f74 : Mb0_01033f74 { char* g; u16 dp, ks; u16* cs; u16* pl; u16* mi; int fd; Pt_01033f74 pf, nf; bool in; Cv_01033f74 cv;
  void tidy() { if (g) fn_00bada44(g); if (cs) fn_00bada44(cs); if (pl) fn_00bada44(pl); if (mi) fn_00bada44(mi); } __attribute__((always_inline)) void init(const Li_01033f74& l) {
  cv = mcvv(); const Lc_01033f74* p = l.gl();
g = 0; cs = 0; pl = 0; mi = 0;
  try { g = mkc(p->mg, (char*)0, cv); cs = mk(in ? p->ics : p->cs, (u16*)0, cv); pl = mk(4 < (u32)p->psg ? "" : p->ps, (u16*)0, cv); mi = mk(4 < (u32)p->nsg ? "-" : p->ns, (u16*)0, cv); } catch (...) { tidy(); throw; }
  dp = mcw(p->mdp[0], 0, cv); ks = mcw(p->mts[0], 0, cv);
  fd = in ? p->ifd : p->fd; if (fd < 0 || 127 <= fd) fd = 0;
  gv(pf, p->psp, p->pcs, p->psg, in); gv(nf, p->nsp, p->ncs, p->nsg, in);
} Mp_01033f74(u32 r, bool i); virtual ~Mp_01033f74(); };
Mp_01033f74::Mp_01033f74(u32 r, bool i) : Mb0_01033f74(r), in(i), cv(Nc()) { Li_01033f74 l("C"); init(l); }
// as ._ZN11Mp_01033f74C1Ejb 01033f74
