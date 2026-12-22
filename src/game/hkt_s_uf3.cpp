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
extern Id id_01039114; extern const Fb* ps_01039114;
typedef Fb B0;
struct Fc_01039114 : B0 { u32 x[4]; void in(const Li& l) __asm__("fn_01032698"); Fc_01039114(u32 r = 0) : B0(r) { Li l("C"); in(l); } virtual ~Fc_01039114() {} };
static inline int gc_01039114(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_01039114; return 4; }
extern "C" const Fb& fn_01039114(const void* const& l) {
  Lk k(0);
  const Fb* sv = ps_01039114;
  u32 id = id_01039114;
  const Fb* pf = fn_00bb0b1c(&l, id);
  if (pf != 0) ; else if (sv != 0) pf = sv; else { gc_01039114(&sv); pf = sv; ps_01039114 = sv; Fb* m = (Fb*)sv; m->inc(); m->reg(); }
  return *(const Fc_01039114*)pf;
}
