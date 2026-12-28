#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[4392]; u32 a4392; char z4396[116]; u32 a4512; char z4516[4]; u64 a4520; /* overlap 4524 u32 */ u32 a4528; char z4532[4]; u32 a4536; u32 a4540; };
 
extern "C" {
int fn_0082a01c(u32, u32, u8);

extern "C" void fn_0083ec74(S* s, int a1) {  *(float*)&s->a4392 = 0.0f; fn_0082a01c(s->a4512, FLD(int, s, 4524), u8(a1)); s->a4520 = s->a4520 & 0x7fffffffffffffffULL; if (a1 != 0) { FLD(float, s, 4524) = 0.0f; } *(float*)&s->a4512 = 0.0f; *(float*)&s->a4536 = 0.0f; *(float*)&s->a4540 = 0.0f; *(float*)&s->a4528 = 0.0f;  }
}
