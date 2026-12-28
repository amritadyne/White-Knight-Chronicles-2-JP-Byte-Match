#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[432]; u32 a432; u32 a436; u32 a440; char z444[2]; FLT a446; char z447[161]; u32 a608; };
 extern char g_00135588_0[]; extern char g_00135588_1[];
extern "C" {
void* fn_00bc2f30(u32, int, u32); int fn_0003273c(void*); int fn_000325bc(void*, void*); int fn_00030b10(void*, u32, int, int, int); int fn_0002f99c(void*, int);

extern "C" int fn_00135588(S* s, int a1, void* a2) { if (s->a440 == 0) { fn_00bc2f30((u32)(s->a432), 0, (u32)(a2)); fn_0003273c((void*)((char*)s + 272)); fn_000325bc((void*)((char*)s + 272), (void*)(g_00135588_1)); fn_00030b10((void*)((char*)s + 272), (u32)(s->a432), (int)(a2), 0, 0); fn_0002f99c((void*)((char*)s + 272), 0); s->a436 = (u32)(a1); s->a440 = (u32)(a2); } if (s->a446 == 0) { fn_00bc2f30((u32)(s->a608), 0, 393216); fn_0003273c((void*)((char*)s + 448)); fn_000325bc((void*)((char*)s + 448), (void*)(g_00135588_0)); fn_00030b10((void*)((char*)s + 448), (u32)(s->a608), 393216, 0, 0); fn_0002f99c((void*)((char*)s + 448), 0); s->a446 = (u8)(1); } return 1; }
}
