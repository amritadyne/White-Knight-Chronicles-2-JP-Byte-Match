#include "wkc2.h"
#include "wkc2.h"
struct S { char z[4324]; char q[4]; }; struct V { void* a; void* b; u32 c; void* d; int e, f; u32 g, h, i, j; int k, l, m; }; extern "C" u8 fn_001c9cbc(V*, u8);
extern "C" u32 fn_00167128(S* s, u32 a, u8 k, u32 b, u32 c, u32 d, int* p, u32 e) { V v = { 0 }; v.j = e; v.h = d; if (p) { v.k = p[0]; v.l = p[1]; v.m = p[2]; } v.b = s->q; v.e = 11; v.a = s; v.c = a; v.i = b; v.g = c; return fn_001c9cbc(&v, k); }
