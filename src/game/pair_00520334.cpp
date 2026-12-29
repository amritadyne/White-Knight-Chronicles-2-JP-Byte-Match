#include "wkc2.h"
struct Sv { u32 t, v; }; extern "C" u32 fn_00041b4c(Sv*); extern "C" float fn_00041b94(Sv*); extern "C" const char* fn_00041bd0(Sv*);
struct S { char p[344]; bool k344; char q[3]; float k348, k352, k356, k360; float k364[4]; float k380[3]; };
extern "C" int fn_00520334(Sv* a, int n, S** ps) { S* s = *ps; s->k348 = fn_00041b94(a++); s->k352 = fn_00041b94(a++); s->k360 = fn_00041b94(a++); s->k356 = fn_00041b94(a++); float* v = s->k364; v[0] = fn_00041b94(a++); v[1] = fn_00041b94(a++); v[2] = fn_00041b94(a++); v[3] = fn_00041b94(a++); s->k344 = fn_00041b4c(a++) != 0; float* w = s->k380; w[0] = fn_00041b94(a++); w[1] = fn_00041b94(a++); w[2] = fn_00041b94(a); return 0; }
