#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[4280]; u32 a4280; u32 a4284; u32 a4288; char z4292[16]; u32 a4308; u32 a4312; u32 a4316; u16 a4320; char z4322[2]; u32 a4324; char z4328[1720]; u64 a6048; /* overlap 6050 u8 */ char z6056[24]; u32 a6080; };
 extern char g_00928368_0[];
extern "C" {
int fn_00bc8b20(void*); int fn_00bc8b80(S*, void*, int);
extern "C" static void __attribute__((noinline)) stub_00927e7c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_00928368(S* s) {  s->a4288 = 0; s->a4280 = 0; fn_00bc8b20((char*)s + 272); s->a4320 = 0; s->a4280 = 0; s->a4284 = 0; fn_00bc8b80(s, g_00928368_0, 30); s->a6048 = s->a6048 & 0x7fffffffffffffffULL; s->a6080 = 0; s->a4308 = -1; s->a4312 = -1; s->a4316 = -1; stub_00927e7c(s); s->a4324 = 0; FIELD(u8, s, 6050) = 0; return 0;  }
}
