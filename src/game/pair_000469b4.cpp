#include "wkc2.h"
extern "C" {
static float __attribute__((noinline)) stub_00044314(void* a0, void* a1, void* a2) { float r; __asm__ volatile ("" : "=r"(r) : "r"(a0), "r"(a1), "r"(a2)); return r; }
void fn_0004e738(void*, void*, u32, int); void fn_0004dbfc(void*, void*, u32, int, u16); void fn_0004dfc8(void*, void*, u32, int, u8); }
extern "C" struct Q { u32 id, tot, vis, n; }; extern "C" void fn_000469b4(void* u, char* q, u32 n, u16 tot, u32 vis, int id, int id2, float* out) { fn_0004e738(u, q, id, 0); fn_0004dbfc(u, q, id, 3, tot); Q x; x.tot = (u16)tot; x.id = id; x.n = (u16)n; x.vis = (u16)vis; *out = stub_00044314(u, q, &x); fn_0004dfc8(u, q, id, 1, ((u16)n < (u16)vis)); fn_0004dfc8(u, q, (u16)id2, 1, ((u16)n < (u16)vis));}
