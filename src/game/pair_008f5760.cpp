#include "wkc2.h"
#include "wkc2.h"
struct T8 { char z[92]; struct A9 { struct { int v, k; } e[5]; } a; struct B9 { struct { int k; void* v; } e[4]; } b; }; extern const T8 g_011bb798;
extern "C" int fn_008f5760(void*, int k) { T8::A9 t = g_011bb798.a; int i = 0; for (int* p = &t.e[0].k; i < 5; i++, p += 2) if (*p == k) return (u8)t.e[i].v; return 2; }
