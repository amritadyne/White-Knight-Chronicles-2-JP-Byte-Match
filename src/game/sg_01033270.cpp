// for: 1033270
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"

extern "C" u32 sl_(const char*) throw() __asm__("fn_00b93984");
//BODY
extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv_01033270 { void* a; int b; }; static inline Cv_01033270 mcv() { Cv_01033270 c; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
struct Mb { void* a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };
extern "C" int m2w_01033270(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16* mk(const char* p, u16*, const Cv_01033270& c) {
  Mb s1; u32 cnt = sl_(p) + 1; u32 c1 = cnt; u32 wn; const char* p1 = p; int n; u16 w;
  wn = 0; for (; 0 < c1; c1 -= n, p1 += n, ++wn) if ((n = m2w_01033270(&w, p1, c1, &s1, c.a)) <= 0) break;
  ++wn; u16* q = new u16[wn]; u16* p2 = q; Mb s2;
  for (; 0 < wn; --wn, p += n, ++p2) if ((n = m2w_01033270(p2, p, cnt, &s2, c.a)) <= 0) break;
  *p2 = 0; return q;
}
static inline char mc(char c, char*, const Cv_01033270&) { return c; }
struct Tb_01033270 { u32 q0; char* a; u32 q1[2]; char* b; };
extern "C" Tb_01033270* fn_00bbe51c();
struct L2_01033270 { char q[144]; L2_01033270(const char* s) __asm__("fn_00bb247c"); ~L2_01033270() __asm__("fn_00bb0f00"); const char* ga() const { return fn_00bbe51c()->a; } const char* gb() const { return fn_00bbe51c()->b; } u32 gc() const { return 2; } Cv_01033270 gv() const { return mcv(); } };

struct Fb_01033270 { u32 m_4; Fb_01033270(u32 r) : m_4(r) {} virtual ~Fb_01033270() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
struct B0_01033270 : Fb_01033270 { B0_01033270(u32 r) : Fb_01033270(r) {} virtual ~B0_01033270() {} };
struct Fc_01033270 : B0_01033270 { u16* m_8; u16* m_12; int m_16; Cv_01033270 m_20; void tidy() { if (m_8) fn_00bada44(m_8); if (m_12) fn_00bada44(m_12); } virtual ~Fc_01033270() { tidy(); }
  Fc_01033270(u32 r = 0) : B0_01033270(r) { L2_01033270 l("C"); init(l); }
  void init(const L2_01033270& l) { m_20 = l.gv(); m_8 = 0; m_12 = 0;
  try { m_8 = mk(l.ga(), (u16*)0, m_20); m_12 = mk(l.gb(), (u16*)0, m_20); } catch (...) { tidy(); throw; }
  m_16 = l.gc(); } };
unsigned long fn_01033270(const Fb_01033270** p) { if (p != 0 && *p == 0) *p = new Fc_01033270; return 5; }
// as ._Z11fn_01033270PPK11Fb_01033270 01033270
