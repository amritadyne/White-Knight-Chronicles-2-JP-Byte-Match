#include "wkc2.h"
struct M { char p[264]; void* t; }; struct S1 { char p[8]; M* m; }; struct SS { char p[108]; S1* s; }; extern "C" { extern SS* g_0041636c_0; extern u32 g_0041636c_1[]; void fn_003d84fc(void*, u32, int); } inline const u32& mn(const u32& a, const u32& b) { return b < a ? b : a; } inline const u32& mx(const u32& a, const u32& b) { return a < b ? b : a; } inline u32 mn2(u32 a, u32 b) { return a > b ? b : a; } inline u32 mx2(u32 a, u32 b) { return a < b ? b : a; } extern "C" static u32 __attribute__((noinline)) stub_00413e2c(void* p0, u32 p1) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

extern "C" {
extern "C" void fn_0041636c(void* s, u32 k) { u32 n = stub_00413e2c(s, k); S1* a = g_0041636c_0->s; if (!a) return; M* m = a->m; if (!m) return; void* t = m->t; if (!t) return; fn_003d84fc(t, g_0041636c_1[2], mn2(mx2(n, mn2(k, 999999999)), 999999999)); }
}
