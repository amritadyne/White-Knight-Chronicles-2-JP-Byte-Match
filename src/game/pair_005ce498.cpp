#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct S8;  struct S8 { char z0[32]; void* a32; }; struct S { void* a0; u32 a4; S8* a8; u32 a12; u32 a16; };
 
extern "C" {
int fn_0002decc(u32, u32); void fn_0002db70(u32, int);

extern "C" int fn_005ce498(S* s, void* a1, void* a2, void* a3) { u32 v0; if (s->a0 != 0) { return 1; } if (a1 == 0) { return 0; } v0 = (u32)(s->a0); s->a0 = (void*)((a1)); s->a4 = (u32)(fn_0002decc((u32)(a1), (u32)(a2))); s->a8 = (S8*)(fn_0002decc((u32)(a1), (u32)(a3))); fn_0002db70((u32)(s->a4), 1); fn_0002db70((u32)(s->a8), 1); s->a12 = (u32)(v0); s->a16 = (u32)(s->a8->a32); return 1; }
}
