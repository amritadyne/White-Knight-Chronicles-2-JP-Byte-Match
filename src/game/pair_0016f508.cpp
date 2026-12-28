#include "wkc2.h"
extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
template<class T> struct Pc { T* o; };
template<class T> struct Rc { Pc<T>* p; Rc() : p(0) {} Rc(const Rc& r) : p(r.p) { if (p) fn_00032e9c(p->o); } ~Rc() { if (p) { fn_00032f00(p->o); p = 0; } } Rc& operator=(const Rc& r) { if (this != &r) { if (p) { fn_00032f00(p->o); p = 0; } p = r.p; if (p) fn_00032e9c(p->o); } return *this; } T* operator->() const { return p->o; } bool ok() const throw() __asm__("fn_00be83ec"); bool nul() const throw() __asm__("fn_00be8408"); };
struct Ob { char p[157]; u8 b157; u8 b158; u8 b159; }; typedef Rc<Ob> R;
struct C; struct N { C* c; char p[16]; N* n; char q[8]; u16 a; }; struct S { char p[4260]; N* h; }; extern "C" { R fn_00159954(C*); }
extern "C" { void ext_0016d7dc(S* s, N* k, R r); static void __attribute__((noinline)) stub_0016d7dc(S* s, N* k, R r) { ext_0016d7dc(s, k, r); } }
extern "C" static inline bool ck(N* n) { return fn_00159954(n->c).ok() && !(n->a & 128); } static inline bool c2(N* n) { return fn_00159954(n->c).ok() && !(n->a >> 7 & 1); } extern "C" { void fn_0016f508(S* s) { for (N* n = s->h; n; n = n->n) { if (!n->c) continue; if (fn_00159954(n->c).ok() && !(n->a & 128)) stub_0016d7dc(s, n, fn_00159954(n->c)); } } }