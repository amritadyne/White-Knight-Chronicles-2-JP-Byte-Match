#include "wkc2.h"
struct S { char p[856012]; void* k; }; struct G { char p[1388]; u32 n; };
extern "C" G g_014146c0; extern "C" u8 fn_00124804(void*, u32, u32, void*, void*, void*, void*, void*); 
extern "C" u8 fn_0010b1b4(S* s, u8 b, void* c, void* d, void* e, void* g, void* h) { return fn_00124804(s->k, g_014146c0.n++, b ? -1 : 0, c, d, e, g, h); }
