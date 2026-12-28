#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S { int z; }; struct S1; struct unk_0063acb4_g2fc4; struct unk_0063acb4_a1; struct S1 { u32 a0; };
struct unk_0063acb4_g2fc4 { char pad_0[84]; u32 f_54; }; struct unk_0063acb4_a1 { u32 f_0; }; struct unk_0063acb4_l { u32 f_0; }; extern unk_0063acb4_g2fc4  const g_0063acb4_0; extern char g_0063acb4_1[]; extern char g_0063acb4_2[];
extern "C" {
void* fn_0002b45c(int); void* fn_00038db0(u32, void*, void*); int fn_00033e5c(void*, u32, u32, u32, int);
extern "C" static s64 __attribute__((noinline)) stub_0063a604(void* p0, u32 p1, u32 p2) { s64 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
extern "C" u64 fn_0063acb4(S* s, S1* a1) { char* t0; char* t1; char* t3; unk_0063acb4_l l; l.f_0 = 0; t0 = (char*)(fn_0002b45c((int)(int(g_0063acb4_0.f_54)))); t1 = (char*)(fn_00038db0((u32)(a1->a0), (void*)(g_0063acb4_1), (void*)(&l))); if (t1 != 0) { fn_00033e5c((void*)((char*)s + 48), (u32)(t1), (u32)(l.f_0), (u32)(t0), 0); t3 = (char*)(fn_00038db0((u32)(a1->a0), (void*)(g_0063acb4_2), (void*)(&l))); if (t3 != 0) { return stub_0063a604((void*)((char*)s + 36), (u32)(t3), (u32)(l.f_0)); } } return 0; }
}
