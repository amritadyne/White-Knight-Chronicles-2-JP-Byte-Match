#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { void fn_00046278(void*); void* fn_00bc2f30(void*, int, u32); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct V16 { u32 a[15]; u32 n; void clr() { __builtin_memset(this, 0, 64); } };
struct M { int c[19]; }; struct A { char p[36]; s16 h36; M m[2]; char a[3840]; char b[3840]; int k7872; char c[1536]; float k9412; int k9416; V16 v; float k9484, k9488; s16 h9492, h9494, h9496, h9498, h9500; bool b0, b1; };
extern "C" void fn_0080530c(A* a) { a->h36 = 0; a->k9412 = 0; M* m = a->m; for (int i = 0; i < 2; i++, m++) fn_00046278(m); a->v.clr(); a->b0 = 0; a->b1 = 0; a->k9484 = 0; fn_00bc2f30(a->a, 0, 3840); fn_00bc2f30(a->b, 0, 3840); a->k7872 = 0; a->h9492 = 0; a->h9494 = 0; fn_00bc2f30(a->c, 0, 1536);
a->k9416 = 0;
a->h9496 = 0;
a->h9498 = 0;
a->h9500 = 0;
a->k9488 = 0;
}
