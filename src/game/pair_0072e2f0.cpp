#include "wkc2.h"
template<class T, int S, int O> struct AR { char z[O]; struct E { T f; char y[S - sizeof(T)]; } e[1024]; };
#define ARR(T, S, O, p, i) (((AR<T, S, O>*)(p))->e[i].f)
typedef bool FLT;
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S; struct S3; struct unk_0072e2f0_a3; struct S { char z0[36]; u32 a36; char z40[156]; u32 a196; char z200[24]; FLT a224; char z225[3]; u32 a228; u32 a232; char z236[4]; u32 a240; u32 a244; u32 a248; char z252[826]; FLT a1078; char z1079[1]; u32 a1080; u32 a1084; u32 a1088; }; struct S3 { char z0[4]; u32 a4; };
struct unk_0072e2f0_a3 { char pad_0[4]; u32 f_4; }; 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool); int fn_006b0dcc(u32, u32);
static void __attribute__((noinline)) stub_0072d718(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_0072e2f0(S* s, int a1, W* w, S3* a3) { LT v1; void* v = w->v; WW* d = (WW*)w; fn_0004dfc8(d, v, (u32)(s->a228), 1, 0); fn_0004dfc8(d, v, (u32)(ARR(u32, 4, 196, s, s->a1084)), 1, 0); fn_0004dfc8(d, v, (u32)(s->a248), 1, 0); for (v1 = (int)(0); v1 < 2; v1++) { fn_0004dfc8(d, v, (u32)((char*)ARR(u32, 4, 196, s, s->a1088) + v1), 1, 0); fn_0004dfc8(d, v, (u32)((char*)ARR(u32, 4, 196, s, s->a1080) + v1), 1, 0); } fn_0004dfc8(d, v, (u32)(s->a232), 1, 0); fn_0004dfc8(d, v, (u32)(s->a244), 1, 0); fn_0004dfc8(d, v, (u32)(s->a196), 1, 0); fn_006b0dcc((u32)(s->a36), (u32)(a3->a4)); fn_0004dfc8(d, v, (u32)(s->a244), 1, 0); fn_0004dfc8(d, v, (u32)(s->a240), 1, 0); fn_0004dfc8(d, v, (u32)(s->a196), 1, 0); stub_0072d718(s); s->a224 = (u8)(0); s->a1078 = (u8)(0); return 1; }
}
