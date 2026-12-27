#include "wkc2.h"
#include "wkc2.h"
struct S { u32 a; u32 p; int z; int cap; u32 pos; u32 id; bool own; }; extern "C" { void fn_00bc2ee0(void*, const void*, u32); void fn_00bc2f30(void*, int, u32); }
extern "C" void* fn_00034668(S* s, const void* c, u32 n, int k) { u32 r = 0; if (s->own) r = s->cap - s->pos; if (r < n) return 0; void* d = (void*)(s->a + s->pos); fn_00bc2ee0(d, c, n); s->pos += n; s->id = k + s->id; return d; }
