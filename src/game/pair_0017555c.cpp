#include "wkc2.h"
extern "C" { void fn_00bc3740(void*); void fn_00bc3750(void*); void fn_000f3500(int, void*, int); }
struct Ha { void* h; ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct Hb { void* h; ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
struct Ob { virtual void z(); virtual void del(); volatile int n; };
static inline int dec(volatile int* p) { --*p; return *p; }
struct Rd { Ob* p; ~Rd() { if (p) { if (dec(&p->n) == 0) p->del(); p = 0; } } };
struct Se { u32 a; Hb h; ~Se() {} };
struct Rc0 { volatile int n; ~Rc0() {} }; struct Sa : Rc0 { Se e[2]; void operator delete(void* q, __SIZE_TYPE__ k) { fn_000f3500(0, q, k); } }; struct Rs { Sa* p; ~Rs() { if (p) { if (dec(&p->n) == 0) delete p; p = 0; } } };
struct P4 { char p[4]; ~P4() {} }; struct P96 { char p[96]; ~P96() {} }; struct P32 { char p[32]; ~P32() {} }; struct Hx { ~Hx() {} }; extern "C" void fn_000bf800(void*); extern "C" void fn_00032f00(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); void fin() { fn_000bf800(this); } };
struct Pc { void* o; }; struct Rc { Pc* p; ~Rc() { if (p) { fn_00032f00(p->o); p = 0; } } };
struct M1 { char p[404]; ~M1() __asm__("fn_001fba28"); }; struct M2 { char p[2696]; ~M2() __asm__("fn_001dcb34"); }; struct M3 { char p[2476]; ~M3() __asm__("fn_001aa964"); }; struct M4 { char p[52]; ~M4() __asm__("fn_00227478"); };
struct T3 { u32 z; Rd a, b; ~T3() {} }; struct T4 { u32 z; Rd a, b; Rs c; ~T4() {} };
struct X : Bs { void* self; u32 q[3]; virtual ~X() { fin(); } }; struct D_0017555c { X x; struct { Hb x; } a, b; char c[4000]; Rc d, e; Rs f; char g[20]; M1 h; M2 i; int j; M3 k; M4 l; int m; T4 n; ~D_0017555c(); };
D_0017555c::~D_0017555c() { }
