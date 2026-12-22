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
extern Id id_010346e0; extern const Fb* ps_010346e0;
struct B0 : Fb { B0(u32 r) : Fb(r) {} virtual ~B0() {} };
struct Mp_010346e0 : B0 { int x[8]; char m_40; int y[2]; void in(const Li& l) __asm__("fn_01031c64"); Mp_010346e0(u32 r, bool i) : B0(r), m_40(i) { Li l("C"); in(l); } virtual ~Mp_010346e0() {} };
typedef Mp_010346e0 M1;
struct Fc_010346e0 : M1 { Fc_010346e0(u32 r = 0) : M1(r, true) {} virtual ~Fc_010346e0() {} };
static inline int gc_010346e0(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_010346e0; return 4; }
extern "C" const Fb& fn_010346e0(const void* const& l) {
  Lk k(0);
  const Fb* sv = ps_010346e0;
  u32 id = id_010346e0;
  const Fb* pf = fn_00bb0b1c(&l, id);
  if (pf != 0) ; else if (sv != 0) pf = sv; else { gc_010346e0(&sv); pf = sv; ps_010346e0 = sv; Fb* m = (Fb*)sv; m->inc(); m->reg(); }
  return *(const Fc_010346e0*)pf;
}
