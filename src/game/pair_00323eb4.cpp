#include "wkc2.h"
#include "wkc2.h"
struct C { int z; void* w; }; extern C* g_014fae3c;
struct S { char z[16]; u32 id; }; extern "C" void* fn_001684d8(void*, u32);
extern "C" u32 fn_00323eb4(S* s) { u32 st = s->id; do { u32 id = s->id; s->id = (((id & 0x0ffffff0) + 16) & 0x0ffffff0) | 0x20000000; if (!g_014fae3c->w) return id; if (!fn_001684d8(g_014fae3c->w, id)) return id; } while (s->id != st); return 0; }
