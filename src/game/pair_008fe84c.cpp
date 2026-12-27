#include "wkc2.h"
extern "C" {
float fn_00bc96a0(void*, void*, void*);
void fn_00bc86b0(void*, void*, u32, int); void fn_00bc8da0(void*, void*, u32, int, u16); void fn_00bc8110(void*, void*, u32, int, u8); }
extern "C" struct Q { u32 id, tot, vis, n; }; extern "C" void fn_008fe84c(void* s, char* u, void* q, int n, int tot, int vis, int id, int id2, float* out) { fn_00bc86b0(u, q, id, 0); fn_00bc8da0(u, q, id, 3, tot); Q x; x.tot = (u16)tot; x.id = id; x.n = (u16)n; x.vis = (u16)vis; *out = fn_00bc96a0(u, q, &x); bool b = (u16)n < (u16)vis; fn_00bc8110(u, q, id, 1, b); fn_00bc8110(u, q, (u16)id2, 1, b); }
