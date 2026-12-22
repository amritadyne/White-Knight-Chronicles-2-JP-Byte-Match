#include "wkc2.h"
#include "wkc2_xstring.h"
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) throw() __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
extern "C" void fn_00bb0aa8(void* f);
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234");
  void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } void reg() { fn_00bb0aa8(this); } };
extern "C" Fb* fn_00bb0b1c(const void* l, u32 id);
extern u32 idcnt;
struct Id { u32 id; operator u32() { if (id == 0) { Lk l(0); if (id == 0) id = ++idcnt; } return id; } };
extern Id id_0103bdb0; extern const Fb* ps_0103bdb0;
typedef const char* G1; extern G1 ga_0103bdb0, gb_0103bdb0, gd_0103bdb0; int g1_0103bdb0(); int g2_0103bdb0(); struct Cq { int a, b; }; static inline Cq gq() { Cq c; c.a = g1_0103bdb0(); c.b = g2_0103bdb0(); return c; }
struct B0 : Fb { B0(u32 r) : Fb(r) {} virtual ~B0() {} };
struct Fc_0103bdb0 : B0 { G1 m_8, m_12, m_16; u32 m_20; Cq m_24; Fc_0103bdb0(u32 r = 0) : B0(r) { Li l("C"); in(l); } void in(const Li& l) { G1 v8 = ga_0103bdb0; G1 v12 = gb_0103bdb0; G1 v16 = gd_0103bdb0; m_20 = 0; m_12 = v12; m_16 = v16; m_8 = v8; m_24 = gq(); } virtual ~Fc_0103bdb0() {} };
static inline int gc_0103bdb0(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_0103bdb0; return 4; }
extern "C" const Fb& fn_0103bdb0(const void* const& l) {
  Lk k(0);
  const Fb* sv = ps_0103bdb0;
  u32 id = id_0103bdb0;
  const Fb* pf = fn_00bb0b1c(&l, id);
  if (pf != 0) ; else if (sv != 0) pf = sv; else { gc_0103bdb0(&sv); pf = sv; ps_0103bdb0 = sv; Fb* m = (Fb*)sv; m->inc(); m->reg(); }
  return *(const Fc_0103bdb0*)pf;
}
