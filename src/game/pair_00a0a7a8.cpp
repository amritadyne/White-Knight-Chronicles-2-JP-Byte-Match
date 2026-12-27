#include "wkc2.h"
struct A { char z[8]; }; struct B { int a; }; struct D : A, B { }; extern "C" { u32 fn_00a32a04(); u32 fn_00a2e6f8(u32); D* fn_00a0b4ac(int); u32 fn_00a329c8();
extern "C" u32 fn_00a0a7a8(B** o, int k) { if (!o) return 3; *o = 0; u32 r = fn_00a2e6f8(fn_00a32a04()); if (r) return r; D* p = fn_00a0b4ac(k); if (p) *o = p; r = fn_00a2e6f8(fn_00a329c8()); return r; } }
