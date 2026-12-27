#include "wkc2.h"
#include "wkc2.h"
struct S { bool z[4324]; char q[4]; }; struct V { void* a; void* b; int c; void* d; int e, f; int g, h, i, j; int k, l, m; }; extern "C" u8 fn_001c9cbc(V*, u8);
extern "C" u32 fn_00165800(S* s, int a, int k, int b, u32 c, u32 d, int* p, u32 e) { V v = { 0 }; v.a = s; v.e = 11; v.c = a; v.g = c; v.i = b; v.h = d; v.b = s->q; v.d = p; v.j = e; if (0 != p) { v.k = p[2]; v.l = p[3]; v.m = p[4]; } return fn_001c9cbc(&v, k);}
