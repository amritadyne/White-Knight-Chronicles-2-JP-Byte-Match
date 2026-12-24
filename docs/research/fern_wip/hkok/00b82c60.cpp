extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { void fn_00b82604(); void fn_00b82608(); void fn_00b826fc(); void fn_00b82818(); void fn_00b8290c(); void fn_00b829c0(); void fn_00b82aa4(); }
typedef void (*Fn)();
struct O { u32 z[35]; u32 w140, z1, w148; };
struct Gg { u32 z[2]; u32 a; u32 b; u32 c; }; extern Gg g __asm__("lbl_G");
static const Fn tb[] = { fn_00b82604, fn_00b82608, fn_00b826fc, fn_00b82818, fn_00b8290c, fn_00b829c0 };
void f(O* o) { u32 a = o->w148; u32 c = o->w140; g.c = c; g.b = (u32)o; g.a = a; for (int i = 0; i < 6; i++) if (tb[i] != fn_00b82aa4) tb[i](); }
// as ._Z1fP1O 00b82c60
