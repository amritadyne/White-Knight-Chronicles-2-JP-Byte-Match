// for: 1033270
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"
//BODY
extern "C" int fn_00b95b68(); extern "C" int fn_00b97b68(); extern "C" void fn_00bada44(void* p) throw();
struct Cv { void* a; int b; }; static inline Cv mcv() { Cv c; c.a = (void*)fn_00b95b68(); c.b = fn_00b97b68(); return c; }
void* operator new[](unsigned int n) __asm__("fn_00bb31f0");
@{struct Mb { void* a; u16 b, c; Mb() { a = 0; b = 0; c = 0; } };@|struct Mb { void* a; u16 b, c; Mb() : a(0), b(0), c(0) {} };@|struct Mb { void* a; u16 b, c; Mb() { c = 0; b = 0; a = 0; } };@|struct Mb { void* a; u16 b, c; Mb() { b = 0; c = 0; a = 0; } };@}
extern "C" int m2w_@A(u16* w, const char* s, u32 n, Mb* st, void* cv) __asm__("fn_00ba4e44");
static inline u16* mk(const char* p, u16*, const Cv& c) {
  @{Mb s1; u32 cnt = fn_00b93984(p) + 1; u32 c1 = cnt; u32 wn; const char* p1 = p; int n; u16 w;@|u32 cnt, c1, wn; const char* p1; int n; u16 w; Mb s1; cnt = fn_00b93984(p) + 1; c1 = cnt; p1 = p;@}
  @{wn = 0; for (; 0 < c1;@|for (wn = 0; 0 < c1;@} c1 -= n, p1 += n, ++wn) if ((n = m2w_@A(&w, p1, c1, &s1, c.a)) <= 0) break;
  ++wn; u16* q = new u16[wn]; u16* p2 = q; Mb s2;
  for (; 0 < wn; --wn, p += n, ++p2) if ((n = m2w_@A(p2, p, cnt, &s2, c.a)) <= 0) break;
  *p2 = 0; return q;
}
static inline char mc(char c, char*, const Cv&) { return c; }
struct Tb { u32 q0; char* a; u32 q1[2]; char* b; };
extern "C" Tb* fn_00bbe51c();
struct L2 { char q[144]; L2(const char* s) __asm__("fn_00bb247c"); ~L2() __asm__("fn_00bb0f00"); @{const char* ga() const { return fn_00bbe51c()->a; } const char* gb() const { return fn_00bbe51c()->b; } u32 gc() const { return 2; }@|const char* ga() const { return (const char*)fn_00bbe51c()->a; } const char* gb() const { return (const char*)fn_00bbe51c()->b; } int gc() const { return 2; }@} Cv gv() const { return mcv(); } };

struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234"); };
@{struct B0 : Fb { B0(u32 r) : Fb(r) {} virtual ~B0() {} };@|typedef Fb B0;@}
struct Fc_@A : B0 { u16* m_8; u16* m_12; int m_16; Cv m_20; void tidy() { if (m_8) fn_00bada44(m_8); if (m_12) fn_00bada44(m_12); } virtual ~Fc_@A() { tidy(); }
  Fc_@A(u32 r = 0) : B0(r) { L2 l("C"); init(l); }
  void init(const L2& l) { @{m_20 = l.gv();@|m_20 = mcv();@} @{m_12 = 0; m_8 = 0;@|m_8 = 0; m_12 = 0;@|m_8 = m_12 = 0;@|m_12 = m_8 = 0;@}
  try { m_8 = mk(l.ga(), (u16*)0, m_20); m_12 = mk(l.gb(), (u16*)0, m_20); } catch (...) { tidy(); throw; }
  m_16 = l.gc(); } };
unsigned long fn_@A(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_@A; return 5; }
