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
extern Id id_0103491c; extern const Fb* ps_0103491c;
struct B0 : Fb { B0(u32 r) : Fb(r) {} virtual ~B0() {} };
struct Mp_0103491c : B0 { int x[8]; char m_40; int y[2]; void in(const Li& l) __asm__("fn_01031c64"); Mp_0103491c(u32 r, bool i) : B0(r), m_40(i) { Li l("C"); in(l); } virtual ~Mp_0103491c() {} };
typedef Mp_0103491c M1;
struct Fc_0103491c : M1 { Fc_0103491c(u32 r = 0) : M1(r, false) {} virtual ~Fc_0103491c() {} };
static inline int gc_0103491c(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_0103491c; return 4; }
extern "C" const Fb& fn_0103491c(const void* const& l) {
  Lk k(0);
  const Fb* sv = ps_0103491c;
  u32 id = id_0103491c;
  const Fb* pf = fn_00bb0b1c(&l, id);
  if (pf != 0) ; else if (sv != 0) pf = sv; else { gc_0103491c(&sv); pf = sv; ps_0103491c = sv; Fb* m = (Fb*)sv; m->inc(); m->reg(); }
  return *(const Fc_0103491c*)pf;
}
