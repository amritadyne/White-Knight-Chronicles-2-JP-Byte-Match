#include "wkc2.h"
extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
template<class T> struct Pc { T* o; };
template<class T> struct Rc { Pc<T>* p; Rc() : p(0) {} Rc(const Rc& r) : p(r.p) { if (p) fn_00032e9c(p->o); } ~Rc() { if (p) { fn_00032f00(p->o); p = 0; } } Rc& operator=(const Rc& r) { if (this != &r) { if (p) { fn_00032f00(p->o); p = 0; } p = r.p; if (p) fn_00032e9c(p->o); } return *this; } T* operator->() const { return p->o; } bool ok() const throw() __asm__("fn_00be83ec"); bool nul() const throw() __asm__("fn_00be8408"); };
struct Ob { char p[157]; u8 b157; u8 b158; u8 b159; }; typedef Rc<Ob> R;
struct X; struct C { char p[52]; void* m; X* x; }; struct E { C* c; }; struct S; extern "C" { bool fn_00be89ac(const R*); bool fn_00158474(C*); void fn_002081ac(X*, C*); void fn_0020e104(X*, R); }
extern "C" { bool ext_001693b8(S* s, E* e); static bool __attribute__((noinline)) stub_001693b8(S* s, E* e) { return ext_001693b8(s, e); } }
extern "C" { int fn_001697e4(S* s, E* e, const R* h) { if (!e || fn_00be89ac(h)) return 0; C* c = e->c; if (!c || !c->m) return 0; if (!fn_00158474(c)) return 0; X* x = c->x; if (!x) { if (!stub_001693b8(s, e)) return 0; x = c->x; } fn_002081ac(x, c); fn_0020e104(x, *h); return 1; } }