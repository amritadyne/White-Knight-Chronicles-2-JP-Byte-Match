#include "wkc2.h"
extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
template<class T> struct Pc { T* o; };
template<class T> struct Rc { Pc<T>* p; Rc() : p(0) {} Rc(const Rc& r) : p(r.p) { if (p) fn_00032e9c(p->o); } ~Rc() { if (p) { fn_00032f00(p->o); p = 0; } } Rc& operator=(const Rc& r) { if (this != &r) { if (p) { fn_00032f00(p->o); p = 0; } p = r.p; if (p) fn_00032e9c(p->o); } return *this; } T* operator->() const { return p->o; } T* get() const { return p->o; } bool ok() const throw() __asm__("fn_00be83ec"); bool nul() const throw() __asm__("fn_00be8408"); };
template<class T> struct Lk { Pc<T>* p; Lk(const Rc<T>& r) : p(0) { if (r.p) { p = r.p; fn_00032e9c(p->o); } } ~Lk() { if (p) { fn_00032f00(p->o); p = 0; } } T* operator->() const { return p->o; } T* get() const { return p->o; } };
template<class T> struct Rp { u32 a; int* b; T* get() const { return (T*)(*b + a); } };
template<class T> struct Op { u32 z; Rp<T> r; T* get() const { return z ? r.get() : 0; } };
template<class T> struct Oq { Op<T>* o; T* get() const { return o ? o->r.get() : 0; } };
struct Ob { char p[157]; u8 b157; u8 b158; u8 b159; }; typedef Rc<Ob> R;
struct S { char p[96]; R a[16]; u16 u[16]; u8 n; }; extern "C" bool fn_00be89ac(const R*) throw();
extern "C" { bool ext_001ffc78(S* s, void* k, u32* o); static bool __attribute__((noinline)) stub_001ffc78(S* s, void* k, u32* o) { return ext_001ffc78(s, k, o); } }
extern "C" { bool ext_0020459c(S* s, R r); static bool __attribute__((noinline)) stub_0020459c(S* s, R r) { return ext_0020459c(s, r); } }
extern "C" { void ext_00205798(S* s, R r); static void __attribute__((noinline)) stub_00205798(S* s, R r) { ext_00205798(s, r); } }
extern "C" { void ext_00207128(S* s, R r); static void __attribute__((noinline)) stub_00207128(S* s, R r) { ext_00207128(s, r); } }
extern "C" { int fn_00207888(S* s, R r) { if (fn_00be89ac(&r)) return 0; u32 o; u32 k = *(u32*)&r->p[12]; o = 0; if (stub_001ffc78(s, (void*)k, &o)) return 1; if (!stub_0020459c(s, r)) return 0; stub_00205798(s, r); stub_00207128(s, r); s->a[s->n] = r; s->u[s->n] = 1; s->n++; return 1; } }