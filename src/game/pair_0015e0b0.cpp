#include "wkc2.h"
extern "C" { void fn_00032e9c(void*); void fn_00032f00(void*); }
template<class T> struct Pc { T* o; };
template<class T> struct Rc { Pc<T>* p; Rc() : p(0) {} Rc(const Rc& r) : p(r.p) { if (p) fn_00032e9c(p->o); } ~Rc() { if (p) { fn_00032f00(p->o); p = 0; } } Rc& operator=(const Rc& r) { if (this != &r) { if (p) { fn_00032f00(p->o); p = 0; } p = r.p; if (p) fn_00032e9c(p->o); } return *this; } T* operator->() const { return p->o; } bool ok() const throw() __asm__("fn_00be83ec"); bool nul() const throw() __asm__("fn_00be8408"); };
struct Ob { char p[157]; u8 b157; u8 b158; u8 b159; }; typedef Rc<Ob> R;
struct S { char p[52]; void* m; }; extern "C" { void fn_001adf54(void*, u32); }
extern "C" { R ext_001598f8(S* s, u32 k); static R __attribute__((noinline)) stub_001598f8(S* s, u32 k) { return ext_001598f8(s, k); } }
extern "C" { void ext_0015df44(S* s, u32 k, R r); static void __attribute__((noinline)) stub_0015df44(S* s, u32 k, R r) { ext_0015df44(s, k, r); } }
extern "C" { void ext_001575e8(S* s, u32 k); static void __attribute__((noinline)) stub_001575e8(S* s, u32 k) { ext_001575e8(s, k); } }
extern "C" static inline bool ck(S* s, u32 k) { return stub_001598f8(s, k).ok() && stub_001598f8(s, k)->b157; } extern "C" { void fn_0015e0b0(S* s, u32 k) { if (stub_001598f8(s, k).ok() && stub_001598f8(s, k)->b157) stub_001575e8(s, k + 1); stub_0015df44(s, k, R()); if (s->m) fn_001adf54(s->m, k); } }