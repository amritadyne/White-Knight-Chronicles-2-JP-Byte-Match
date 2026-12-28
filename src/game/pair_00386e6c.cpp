#include "wkc2.h"
typedef u8 FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct S2; struct unk_00386e6c_a2; struct S { char z0[156]; u32 a156; char z160[64]; u32 a224; char z228[3234]; FLT a3462; char z3463[1]; u32 a3464; }; struct S2 { FLT a0; };
struct unk_00386e6c_a2 { u8 f_0; }; 
extern "C" {
int fn_0043e258(u32); int fn_00421228(u32);
static int __attribute__((noinline)) stub_0037cbf8(u32 p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } static int __attribute__((noinline)) stub_00383d90(u32 p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } static int __attribute__((noinline)) stub_00386370(u32 p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_00386e6c(S* s, int a1, S2* a2) { char* v0; u32 v1;  v1 = (u32)(s->a3464); a2->a0 = 0; switch (v1) { case 10: { stub_0037cbf8((u32)(((char*)((char*)s + 384))), 1); stub_00383d90((u32)(((char*)((char*)s + 384))), 18010); stub_00383d90((u32)(((char*)((char*)s + 384))), 18050); stub_00383d90((u32)(((char*)((char*)s + 384))), 18060); s->a3464 = (u32)(s->a3464 + 10); return 1; } case 20: { stub_00386370((u32)(((char*)((char*)s + 384)))); if (s->a3462 == 0) { return 0; } fn_00421228((u32)(s->a224)); s->a3464 = (u32)(s->a3464 + 20); return 1; } case 30: { fn_0043e258((u32)(s->a156)); s->a3464 = (u32)(s->a3464 + 10); return 1; } default: { a2->a0 = 1; return 1; } }  }
}
