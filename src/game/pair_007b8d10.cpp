#include "wkc2.h"
extern "C" { void* fn_00bc2f30(void*, int, u32); u32 fn_006ab6d0(void*); u8 fn_006ab5e0(void*); u32* fn_006aba1c(void*); u32* fn_006ab8a0(void*); u32* fn_006ab8b0(void*); char* fn_00bc31f0(char*, const char*); }
struct E { char z[76]; }; struct R { int t; char n[64]; u32 p68; u8 k; char z1[3]; E e; u16 h152; u8 b154, b155; u16 h156; char z2[2]; u32 a160, a164, a168, a172, a176, a180; char z3[40]; bool on; char z4[23]; void set(u32 a, u8 b) { k = b; p68 = a; } R() { h156 = 0; fn_00bc2f30(this, 0, 248); } };
struct S { char y0[36]; void* w; char y1[4]; u32 x; char y2[14656]; int e0[3]; E e[1]; int sel; char y4[1190]; u16 h; };
extern "C" R fn_007b8d10(S* s) { R r; r.t = 50; u32 t = fn_006ab6d0(s->w); u16 x1 = s->sel; r.k = x1; E& e = s->e[s->sel]; r.p68 = t; r.e = e; r.h152 = 0; r.b155 = fn_006ab5e0(s->w); r.h156 = s->h; r.on = 1; r.a160 = *fn_006aba1c(s->w); u32 x0 = s->x; r.a164 = 31922; r.a168 = x0; r.a172 = 31926; return r; }
