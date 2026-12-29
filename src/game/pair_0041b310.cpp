#include "wkc2.h"
struct S { u32 k0; char* k4; char* k8; };
extern "C" void* fn_00bc2f30(void*, int, u32);
extern "C" int fn_00bc3120(char*, const char*, ...);
extern "C" static void __attribute__((noinline)) stub_00412a54(S* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
extern "C" static void __attribute__((noinline)) stub_0041afc8(S* p0, int p1, const char* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
extern "C" static void __attribute__((noinline)) stub_00412b40(S* p0, int p1, int p2, float p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "f"(p3), "r"(p4)); }
extern "C" static void __attribute__((noinline)) stub_0041b28c(S* p0) { __asm__ volatile ("" : : "r"(p0)); }
extern "C" int fn_0041b310(S* s) { fn_00bc2f30(s->k4, 0, 17856); fn_00bc2f30(s->k8, 0, 2976); for (int i = 0; i != 15; i++) stub_00412a54(s, i); stub_0041afc8(s, 0, "Total Play Timer"); stub_00412b40(s, 0, 0, 0.0f, 1); for (int i = 1; i != 9; ) { char b[32]; fn_00bc3120(b, "Quest Timer %2d", i++); stub_0041afc8(s, i + 2, b); } stub_0041afc8(s, 3, "LogicStone Timer"); stub_00412b40(s, 3, 0, 0.0f, 1); stub_0041b28c(s); return 1; }
