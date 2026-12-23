// for: 1025020
// flags: -O2
#include "wkc2.h"
#include "wkc2_xstring.h"
//BODY
struct Li { char x[144]; Li(const char* s) __asm__("fn_00bb247c"); ~Li() __asm__("fn_00bb0f00"); };
void lock_(int n) __asm__("fn_00b97664"); void unlock_(int n) throw() __asm__("fn_00b975e8");
struct Lk { Lk(int) { lock_(0); } ~Lk() { unlock_(0); } };
extern "C" void fn_00bb0aa8(void* f);
struct Fb { u32 m_4; Fb(u32 r) : m_4(r) {} virtual ~Fb() {} void operator delete(void* p) { fn_00bada68(p); } static void* operator new(unsigned int n) throw() __asm__("fn_00bb3234");
  void inc() { Lk l(0); if (m_4 < (u32)-1) ++m_4; } void reg() { fn_00bb0aa8(this); } };
extern "C" Fb* fn_00bb0b1c(const void* l, u32 id);
extern u32 idcnt;
struct Id { u32 id; operator u32() { if (id == 0) { Lk l(0); if (id == 0) id = ++idcnt; } return id; } };
@{typedef bool NC;@|typedef unsigned char NC;@}
extern Id id_@A; extern const Fb* ps_@A;
@{struct B0 : Fb { B0(u32 r) : Fb(r) {} virtual ~B0() {} virtual NC noconv() const; };@|struct B0 : Fb { B0(u32 r) : Fb(r) {} virtual NC noconv() const; };@|struct B00 : Fb { B00(u32 r) : Fb(r) {} virtual ~B00() {} virtual NC noconv() const; }; struct B0 : B00 { B0(u32 r) : B00(r) {} virtual ~B0() {} };@}
struct Fc_@A : B0 { void in(const Li& l) {} Fc_@A(u32 r = 0) : B0(r) { Li l("C"); in(l); } virtual ~Fc_@A() {} };
static inline int gc_@A(const Fb** p) { if (p != 0 && *p == 0) *p = new Fc_@A; return 2; }
static inline const Fc_@A& uf_@A(const void* const& l) {
  Lk k(0);
  const Fb* sv = ps_@A;
  u32 id = id_@A;
  const Fb* pf = fn_00bb0b1c(&l, id);
  if (pf != 0) ; else if (sv != 0) pf = sv; else { gc_@A(&sv); pf = sv; ps_@A = sv; Fb* m = (Fb*)sv; m->inc(); m->reg(); }
  return *(const Fc_@A*)pf;
}
@{typedef char* E1; typedef char* E2;@|typedef u32 E1; typedef u32 E2;@|typedef int E1; typedef int E2;@|typedef char* E1; typedef int E2;@}
struct Sb_@A { void* v; char lk[4]; E1 gf, pf; E1 *igf, *ipf; E1 gn, pn; E1 *ign, *ipn; E2 ge, pe; E2 *ige, *ipe; char q[8]; long long gc, pc; long long *igc, *ipc;
  void setp(E1 a, E1 b) { *ipf = a; *ipn = a; *ipe = (E2)(@{b - a@|b@}); } void setg(E1 a, E1 b, E1 c) { *igf = a; *ign = b; *ige = (E2)(@{c - b@|c@}); }
  void ini() { @{igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; ige = &ge; ipe = &pe; igc = &gc; ipc = &pc;@|igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; igc = &gc; ipc = &pc; ige = &ge; ipe = &pe;@|igc = &gc; ipc = &pc; igf = &gf; ipf = &pf; ign = &gn; ipn = &pn; ige = &ge; ipe = &pe;@} setp(0, 0); setg(0, 0, 0); }
};
struct Fl_@A : Sb_@A { const Fc_@A* cv; @{@|void ini() { Sb_@A::ini(); }@}
  void icv(const Fc_@A* p) { @{if (p->noconv()) cv = 0; else { cv = p; ini(); }@|if (p->noconv()) cv = 0; else { cv = p; Sb_@A::ini(); }@|cv = p; if (cv->noconv()) cv = 0; else ini();@|bool nc = p->noconv(); if (nc) cv = 0; else { cv = p; ini(); }@|int nc = p->noconv(); if (nc) cv = 0; else { cv = p; ini(); }@|if ((int)p->noconv() != 0) cv = 0; else { cv = p; ini(); }@} } void ic2(const Fc_@A& p) { if (p.noconv()) cv = 0; else { cv = &p; ini(); } } };
void fn_@A(Fl_@A* t, const void* const& l) { t->icv(&uf_@A(l)); }
