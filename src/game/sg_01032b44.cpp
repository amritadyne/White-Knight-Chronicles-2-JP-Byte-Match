#include "wkc2.h"
#include "wkc2_xstring.h"
extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
struct Lc_01032b44 { char p[44]; char* a; char* b; char* c; char p2[8]; char* d; char* e; };
extern "C" Lc_01032b44* fn_00b90cf0() throw(); extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv_01032b44 { void* a; int b; };
static inline Cv_01032b44 mcv() { Cv_01032b44 c = {0, 0}; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
struct Mb { u32 a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01032b44(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
u16* mk(const char* p, u16*, const Cv_01032b44& c) __asm__("fn_0102b834");
static inline u16* mkx(const char* p, u16* z, const Cv_01032b44& c) { return mk(p, z, c); }
static inline u16* mky(const char* p) { return mk(p, (u16*)0, mcv()); }
static inline u16* mkz(const char* p) { Cv_01032b44 c = mcv(); return mk(p, (u16*)0, c); }
static inline u16 mcw(char c, u16*, const Cv_01032b44& v) { u16 w = 0; Mb s; m2w_01032b44(&w, &c, 1, &s, v.a); return w; }
static inline char* mkc(const char* p, char*, const Cv_01032b44& c) { u32 n = sl_(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }
struct Li_01032b44 { char q[144]; Li_01032b44(const char* s) __asm__("fn_00bb247c"); ~Li_01032b44() __asm__("fn_00bb0f00"); const Lc_01032b44* gl() const { return fn_00b90cf0(); } const char* gf() const { return fn_00b90cf0()->d; } const char* gt() const { return fn_00b90cf0()->e; } Cv_01032b44 gv() const { return mcv(); } };
struct Fb_01032b44 { u32 m_4; Fb_01032b44(u32 r) : m_4(r) {} virtual ~Fb_01032b44() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
static inline u16* mkw(const char* p, const Li_01032b44& l) { return mk(p, (u16*)0, l.gv()); }
struct Np_01032b44 : Fb_01032b44 { char* m_8; u16 m_12, m_14; u16* m_16; u16* m_20;
  void tidy() { if (m_8) fn_00bada44(m_8); if (m_16) fn_00bada44(m_16); if (m_20) fn_00bada44(m_20); }
  Np_01032b44(u32 r = 0) : Fb_01032b44(r) { Li_01032b44 l("C"); init(l); } virtual ~Np_01032b44() { tidy(); }
  void init(const Li_01032b44& l) { const Lc_01032b44* p = l.gl(); m_8 = 0; m_16 = 0; m_20 = 0;
  try { m_8 = mkc(p->b, (char*)0, mcv()); m_16 = mky(l.gf()); m_20 = mky(l.gt()); } catch (...) { tidy(); throw; }
  m_12 = mcw(p->a[0], 0, mcv()); m_14 = mcw(p->c[0], 0, mcv()); } };
unsigned long fn_01032b44(const Fb_01032b44** p) { if (p != 0 && *p == 0) *p = new Np_01032b44; return 4; }
// as ._Z11fn_01032b44PPK11Fb_01032b44 01032b44
