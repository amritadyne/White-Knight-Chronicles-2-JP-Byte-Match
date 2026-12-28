#include "wkc2.h"
extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
template<class T> struct Pc { T* o; };
template<class T> struct Rc { Pc<T>* p; Rc() : p(0) {} Rc(const Rc& r) : p(r.p) { if (p) fn_00032e9c(p->o); } ~Rc() { if (p) { fn_00032f00(p->o); p = 0; } } Rc& operator=(const Rc& r) { if (this != &r) { if (p) { fn_00032f00(p->o); p = 0; } p = r.p; if (p) fn_00032e9c(p->o); } return *this; } T* operator->() const { return p->o; } T* get() const { return p->o; } bool ex() const __asm__("fn_00be8a08"); bool ok() const throw() __asm__("fn_00be83ec"); bool nul() const throw() __asm__("fn_00be8408"); };
template<class T> struct Lk { Pc<T>* p; Lk(const Rc<T>& r) : p(0) { if (r.p) { p = r.p; fn_00032e9c(p->o); } } ~Lk() { if (p) { fn_00032f00(p->o); p = 0; } } T* operator->() const { return p->o; } T* get() const { return p->o; } };
template<class T> struct Rp { u32 a; int* b; T* get() const { return (T*)(*b + a); } };
template<class T> struct Op { u32 z; Rp<T> r; T* get() const { return z ? r.get() : 0; } };
template<class T> struct Oq { Op<T>* o; T* get() const { return o ? o->r.get() : 0; } };
struct Ob { char p[157]; u8 b157; u8 b158; u8 b159; }; typedef Rc<Ob> R;
struct D { char p[12]; u32 k; }; typedef Rc<D> Rd; struct S { char p[32]; R h; char q[8]; Rd a[16]; int n; }; extern "C" { void fn_002026f4(Ob*, u32); bool fn_00be8a08(const Rd*); void fn_00bf2ab8(Rd*); void* fn_00bc2ee0(void*, const void*, u32); }
extern "C" { void ext_0020b670(S* s, u32 k); static void __attribute__((noinline)) stub_0020b670(S* s, u32 k) { ext_0020b670(s, k); } }
extern "C" { void fn_0020d738(S* s, u32 k) { stub_0020b670(s, k); fn_002026f4(Lk<Ob>(s->h).get(), k); int n = s->n; for (u32 i = 0; i < n; i++) {Rd* p = &s->a[i]; if (fn_00be8a08(p) && s->a[i]->k == k) { fn_00bf2ab8(p); s->n--; fn_00bc2ee0(p, p + 1, (s->n - i) * 4); return; } } } }