#include "wkc2.h"
struct H { u32 k; void rel(void* q); }; extern "C" void fn_00bc5c30(void*, u32); extern "C" void fn_00bc5c40(void*, void*); inline void H::rel(void* q) { if (k) { fn_00bc5c30(q, k); fn_00bc5c40(q, this); k = 0; } } struct S { int z[9]; H h; }; extern u32 g_002080cc_0;
extern "C" void fn_002080cc(S* s) { H* h = &s->h; void* q = (void*)g_002080cc_0; if (h->k) { fn_00bc5c30(q, s->h.k); fn_00bc5c40(q, h); s->h.k = 0; } }
