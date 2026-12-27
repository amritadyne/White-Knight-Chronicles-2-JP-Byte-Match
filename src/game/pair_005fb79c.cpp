#include "wkc2.h"
extern "C" {
float fn_00044314(void*, void*, void*);
void fn_0004e738(void*, void*, u32, int); void fn_0004dbfc(void*, void*, u32, int, u16); void fn_0004dfc8(void*, void*, u32, int, u8); }
extern "C" struct Q { u32 id, tot, vis, n; }; extern "C" void fn_005fb79c(void* s, char* u, void* q, int n, int tot, int vis, int id, int id2, float* out) { fn_0004e738(u, q, id, 0); fn_0004dbfc(u, q, id, 3, tot); Q x; x.tot = (u16)tot; x.id = id; x.n = (u16)n; x.vis = (u16)vis; *out = fn_00044314(u, q, &x); bool b = (u16)n < (u16)vis; fn_0004dfc8(u, q, id, 1, b); fn_0004dfc8(u, q, (u16)id2, 1, b); }
