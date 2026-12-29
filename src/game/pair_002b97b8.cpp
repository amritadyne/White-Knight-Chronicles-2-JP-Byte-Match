#include "wkc2.h"
extern "C" { void fn_00bc3740(void*); void fn_00bc3750(void*); void fn_000f3500(int, void*, int); }
struct Ha { union { void* h; u8 zu7522; }; void nop() {} void rel() { if (h) { fn_00bc3740(h); h = 0; } } ~Ha() { if (h) { fn_00bc3740(h); h = 0; } } };
struct Hb { void* h; ~Hb() { if (h) { fn_00bc3750(h); h = 0; } } };
struct Ob { virtual void z(); virtual void del(); volatile int n; };
static inline int dec(volatile int* p) { --*p; return *p; }
struct Rd { Ob* p; ~Rd() { if (p) { if (dec(&p->n) == 0) p->del(); p = 0; } } };
struct Se { u32 a; Hb h; };
struct Sa { volatile int n; Se e[2]; void operator delete(void* q, __SIZE_TYPE__ k) { fn_000f3500(0, q, k); } };
struct Rs { Sa* p; ~Rs() { if (p) { if (dec(&p->n) == 0) delete p; p = 0; } } };
struct Bz { virtual ~Bz() __asm__("fn_01056694"); void operator delete(void*, __SIZE_TYPE__) __asm__("fn_010566a4"); }; extern "C" void fn_00035cc0(u32); struct Fh { u32 h; ~Fh() { if ((int)h != -1) fn_00035cc0(h); } };struct P4 { char p[4]; ~P4() {} }; struct P96 { char p[96]; ~P96() {} }; struct P32 { char p[32]; ~P32() {} }; struct Hx { ~Hx() {} }; struct In { Ha a; char p[32]; Ha b[3]; char q[96]; Ha c; char r[4]; Ha e; ~In() {} }; struct D_002b97b8 : Bz { virtual ~D_002b97b8(); char p[4]; Ha a; char q[6408]; Ha b, c, d; In i; int f; };
D_002b97b8::~D_002b97b8() { if (f != -1) fn_00035cc0(f); }
