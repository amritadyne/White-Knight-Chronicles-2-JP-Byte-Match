#include "wkc2.h"
struct G { G() {} char z[64]; void* q; }; extern G* g_014a54b8; struct S { char z[292]; int st; char y[108]; float t; char x[4]; u8 on; u8 w; bool on2; }; extern "C" { int fn_00bc3930(void*, int); void fn_00bc3920(void*, int, int);
extern "C" void fn_000def70(S* s) { void* q = g_014a54b8->q; s->on2 = 1; if (q && fn_00bc3930(q, 6321) == 0) { s->st = 3; fn_00bc3920(q, 6321, 1); } s->on = 1; s->t = 2.0f;} }
