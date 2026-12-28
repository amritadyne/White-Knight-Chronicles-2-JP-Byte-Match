#include "wkc2.h"
struct ga_v14 { u16 a0; };
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[224]; u32 a224; char z228[492]; u32 a720; char z724[203408]; u16 a204132; u16 a204134; char z204136[12]; u16 a204148; u16 a204150; char z204152[2]; u16 a204154; char z204156[4]; u16 a204160; char z204162[8]; u16 a204170; char z204172[28]; u16 a204200; };
 
extern "C" {
void fn_0004e444(u32, u32, int, short); void fn_0004dbfc(u32, u32, int, int, u16); void fn_0004e738(u32, u32, u32, short);

extern "C" void fn_0074cb84(S* s) { u32 v0; char* v1; LT v13; char* v14;  v0 = (u32)(FLD(u32, s->a224 + 1000, 404)); v1 = (char*)(s->a224 + 1000); fn_0004e444((u32)(v1), (u32)(v0), 1443, s16(s->a204170)); fn_0004dbfc((u32)(v1), (u32)(v0), 841, 3, u16(s->a204132)); fn_0004dbfc((u32)(v1), (u32)(v0), 905, 3, u16(s->a204148)); fn_0004dbfc((u32)(v1), (u32)(v0), 880, 3, u16(s->a204154)); fn_0004e738((u32)(v1), (u32)(v0), 852, s16(s->a204134)); fn_0004e738((u32)(v1), (u32)(v0), 899, s16(s->a204150)); fn_0004e738((u32)(v1), (u32)(v0), 869, s16(s->a204160)); for (v13 = (int)(0); v13 < s->a204200; v13++) { fn_0004e738((u32)(v1), (u32)(v0), (u32)(v13 + s->a720), s16(((ga_v14*)((char*)s + 204136))[v13].a0)); }  }
}
