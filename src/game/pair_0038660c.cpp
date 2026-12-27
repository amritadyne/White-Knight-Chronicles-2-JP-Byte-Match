#include "wkc2.h"
typedef bool FLT;
struct WW; struct W { char z[404]; void* v; }; struct S; struct S2; struct unk_0038660c_a2; struct S { char z0[244]; u32 a244; u32 a248; char z252[3210]; FLT a3462; char z3463[1]; u32 a3464; }; struct S2 { FLT a0; };
struct unk_0038660c_a2 { u8 f_0; }; 
extern "C" {
int fn_0045c898(u32); int fn_0045c324(u32);
static int __attribute__((noinline)) stub_0037cbf8(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } static int __attribute__((noinline)) stub_00383d90(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; } static int __attribute__((noinline)) stub_00386370(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
extern "C" int fn_0038660c(S* s, int a1, S2* a2) { a2->a0 = 0; switch (s->a3464) { case 10: { stub_0037cbf8((char*)s + 384, 1); stub_00383d90((char*)s + 384, 26010); stub_00383d90((char*)s + 384, 26020); stub_00383d90((char*)s + 384, 26030); stub_00383d90((char*)s + 384, 26040); stub_00383d90((char*)s + 384, 26050); s->a3464 = s->a3464 + 10; return 1; } case 20: { stub_00386370((char*)s + 384); if (s->a3462 != 0) { s->a3464 = s->a3464 + 10; return 1; } return 0; } case 30: { stub_00386370((char*)s + 384); if (s->a3462 == 0) { return 0; } fn_0045c898(s->a244); fn_0045c324(s->a248); s->a3464 = s->a3464 + 10; return 1; } default: { a2->a0 = 1; return 1; } } }
}
