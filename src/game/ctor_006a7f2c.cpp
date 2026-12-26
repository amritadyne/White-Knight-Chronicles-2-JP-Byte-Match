#include "wkc2.h"
extern "C" void stub_any();
extern "C" void fn_000bf800(void*);
extern "C" void fn_00bc3830(void*);
extern "C" void fn_00bc3750(void*);
struct Bs { char p[264]; Bs() __asm__("fn_000bf7c0"); virtual ~Bs() __asm__("fn_000bf80c"); virtual void k(); void fin() { fn_000bf800(this); } };
struct X : Bs { void* self; X() { self = this; } virtual ~X() { fin(); } virtual void k(); };

struct P { void* p; P() { fn_00bc3830(this); } ~P() { if (p) { fn_00bc3750(p); p = 0; } } };
struct D_006a7f2c { X x; int z[2]; P a, b; int y; u32 f292; char q[512]; u32 f808; D_006a7f2c(); };
D_006a7f2c::D_006a7f2c() { f292 = 0; f808 = 0; }
struct D_006a803c { X x; int z[2]; P a, b; int y; u32 f292; char q[512]; u32 f808; D_006a803c(); };
D_006a803c::D_006a803c() { f292 = 0; f808 = 0; }
