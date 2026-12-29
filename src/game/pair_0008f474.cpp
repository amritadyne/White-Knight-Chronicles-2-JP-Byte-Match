#include "wkc2.h"
extern "C" { void fn_00bc3740(void*); void fn_00bc3750(void*); void fn_000f3500(int, void*, int); }
struct Ha { void* h; ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct Hb { void* h; ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
struct Ob { virtual void z(); virtual void del(); volatile int n; };
static inline int dec(volatile int* p) { --*p; return *p; }
struct Rd { Ob* p; ~Rd() { if (p) { if (dec(&p->n) == 0) p->del(); p = 0; } } };
struct Se { u32 a; Hb h; };
struct Rc0 { volatile int n; ~Rc0() {} }; struct Sa : Rc0 { Se e[2]; void operator delete(void* q, __SIZE_TYPE__ k) { fn_000f3500(0, q, k); } }; struct Rs { Sa* p; ~Rs() { if (p) { if (dec(&p->n) == 0) delete p; p = 0; } } };
struct E12 { Rd r; u32 a, b; }; struct H20 { Hb h; char p[16]; }; struct P5 { char p[52]; }; struct D_0008f474 { P5 p; Rs a, b; char q[16]; H20 h0, h1, h2, h3; char r[344]; E12 e[8]; ~D_0008f474(); };
D_0008f474::~D_0008f474() { }
