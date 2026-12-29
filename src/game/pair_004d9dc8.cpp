#include "wkc2.h"
struct V4 { float x, y, z, w; } __attribute__((aligned(16))); struct S { char a[16]; char k16[40]; bool k56; char p[3]; char k60[16]; char k76[16]; };
extern "C" void fn_00bc4df0(void*, int, const void*, int);
extern "C" static void __attribute__((noinline)) stub_004d99ec(V4* p0, S* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_004d9a7c(V4* p0, S* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_004d9ad4(V4* p0, S* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_004d9b9c(V4* p0, S* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_004d9b50(V4* p0, S* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" void fn_004d9dc8(S* s, void* c) { if (!s->k56) return; V4 a, b; stub_004d99ec(&a, s); fn_00bc4df0(c, 232, &a, 4); fn_00bc4df0(c, 235, s->k16, 4); fn_00bc4df0(c, 233, s, 4); stub_004d9a7c(&b, s); fn_00bc4df0(c, 234, &b, 4); stub_004d9ad4(&a, s); fn_00bc4df0(c, 94, &a, 4); stub_004d9b9c(&a, s); fn_00bc4df0(c, 96, &a, 4); fn_00bc4df0(c, 98, s->k76, 4); fn_00bc4df0(c, 97, s->k60, 4); stub_004d9b50(&b, s); fn_00bc4df0(c, 95, &b, 4); }
