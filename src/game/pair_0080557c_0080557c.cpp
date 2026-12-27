#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { void fn_00046278(void*); void* fn_00bc2f30(void*, int, u32); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct V16 { u32 a[15]; u32 n; void clr() { __builtin_memset(this, 0, 64); } };
struct A { char p[36]; char m[76]; V16 v; char a[720]; char b[720]; char c[1152]; char d[3600]; int k6368, k6372, k6376; float k6380, k6384; s16 h6388, h6390, h6392, h6394, h6396, h6398; bool b0, b1, b2; };
extern "C" void fn_0080557c(A* a) { a->k6372 = 0; fn_00046278(a->m); a->v.clr(); a->b1 = 0; a->b2 = 0; a->b0 = 0; a->k6380 = 0; fn_00bc2f30(a->a, 0, 720); fn_00bc2f30(a->b, 0, 720); fn_00bc2f30(a->c, 0, 1152); fn_00bc2f30(a->d, 0, 3600);
a->k6368 = 0;
a->h6388 = 0;
a->h6390 = 0;
a->h6392 = 0;
a->h6394 = 0;
a->k6376 = 0;
a->h6396 = 0;
a->h6398 = 0;
a->k6384 = 0;
}
