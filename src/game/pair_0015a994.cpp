#include "wkc2.h"
extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
template<class T> struct Pc { T* o; };
template<class T> struct Rc { Pc<T>* p; Rc() : p(0) {} Rc(const Rc& r) : p(r.p) { if (p) fn_00032e9c(p->o); } ~Rc() { if (p) { fn_00032f00(p->o); p = 0; } } Rc& operator=(const Rc& r) { if (this != &r) { if (p) { fn_00032f00(p->o); p = 0; } p = r.p; if (p) fn_00032e9c(p->o); } return *this; } T* operator->() const { return p->o; } T* get() const { return p->o; } bool ok() const throw() __asm__("fn_00be83ec"); bool nul() const throw() __asm__("fn_00be8408"); };
template<class T> struct Lk { Pc<T>* p; Lk(const Rc<T>& r) : p(0) { if (r.p) { p = r.p; fn_00032e9c(p->o); } } ~Lk() { if (p) { fn_00032f00(p->o); p = 0; } } T* operator->() const { return p->o; } T* get() const { return p->o; } };
template<class T> struct Rp { u32 a; int* b; T* get() const { return (T*)(*b + a); } };
template<class T> struct Op { u32 z; Rp<T> r; T* get() const { return z ? r.get() : 0; } };
struct Ob { char p[157]; u8 b157; u8 b158; u8 b159; }; typedef Rc<Ob> R;
struct S { char p[1024]; int a[64]; }; struct G { char p[120]; void* m; }; extern "C" { extern G* g_014a54b8; void fn_0001d83c(void*, int, int); }
extern "C" { R ext_00159954(S* s); static R __attribute__((noinline)) stub_00159954(S* s) { return ext_00159954(s); } }
extern "C" { void fn_0015a994(S* s, bool b) { if (stub_00159954(s).nul()) return; void* m = g_014a54b8->m; u8 n = stub_00159954(s)->b159; for (u32 i = 0; i < n; i++) { u32* p = (u32*)&s->a[i]; if ((((*p) ^ (-1)) != 0)) { if (b) fn_0001d83c(m, *p, 1); *p = -1; } } } }