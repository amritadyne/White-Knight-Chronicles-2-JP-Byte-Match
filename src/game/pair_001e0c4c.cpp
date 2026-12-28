#include "wkc2.h"
extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
template<class T> struct Pc { T* o; };
template<class T> struct Rc { Pc<T>* p; Rc() : p(0) {} Rc(const Rc& r) : p(r.p) { if (p) fn_00032e9c(p->o); } ~Rc() { if (p) { fn_00032f00(p->o); p = 0; } } Rc& operator=(const Rc& r) { if (this != &r) { if (p) { fn_00032f00(p->o); p = 0; } p = r.p; if (p) fn_00032e9c(p->o); } return *this; } T* operator->() const { return p->o; } T* get() const { return p->o; } bool ok() const throw() __asm__("fn_00be83ec"); bool ok2() const throw() __asm__("fn_00be8a08"); bool ok3() const throw() __asm__("fn_00be89ec"); bool nul2() const throw() __asm__("fn_00be89cc"); bool nul3() const throw() __asm__("fn_00be89ac"); bool nul4() const throw() __asm__("fn_00be8448"); bool ok4() const throw() __asm__("fn_00be83c4"); bool nul5() const throw() __asm__("fn_00be8428"); bool ok5() const throw() __asm__("fn_00beba10"); bool nul() const throw() __asm__("fn_00be8408"); };
template<class T> struct Lk { Pc<T>* p; Lk(const Rc<T>& r) : p(0) { if (r.p) { p = r.p; fn_00032e9c(p->o); } } ~Lk() { if (p) { fn_00032f00(p->o); p = 0; } } T* operator->() const { return p->o; } T* get() const { return p->o; } };
template<class T> struct Rp { u32 a; int* b; T* get() const { return (T*)(*b + a); } };
template<class T> struct Op { u32 z; Rp<T> r; T* get() const { return z ? r.get() : 0; } };
template<class T> struct Oq { Op<T>* o; T* get() const { return o ? o->r.get() : 0; } };
struct Ob { char p[157]; u8 b157; u8 b158; u8 b159; }; typedef Rc<Ob> R;
struct Oe { u32 q[4]; }; struct M; struct S { char p[36]; M* m; char q[12]; R h; Rc<Oe> k; }; extern "C" { R fn_001f3ec0(M*, void*); Rc<Oe> fn_001f3794(M*, void*); }
extern "C" { void ext_001e07f8(S* s, R r); static void __attribute__((noinline)) stub_001e07f8(S* s, R r) { ext_001e07f8(s, r); } }
extern "C" { int fn_001e0c4c(S* s, int k, void* id) { M* m = s->m; if (k == 0) { R h = fn_001f3ec0(m, id); if (h.ok()) { stub_001e07f8(s, h); s->h = h; return 1; } } else if (k == 1) { Rc<Oe> h = fn_001f3794(m, id); if (h.ok2()) { s->k = h; return 1; } } return 0; } }