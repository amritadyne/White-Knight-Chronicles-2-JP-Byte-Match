#include "wkc2.h"
#include "wkc2.h"
struct C { int z; void* b; }; extern C* g_014fae3c;
extern void* g_014dcb38; struct E { int z; u32 id; }; extern "C" { void* fn_001684d8(void*, u32); E* fn_002389a0(void*, u32); }
extern "C" void* fn_002918d4(u32 k, void** o) { void* h = fn_001684d8(g_014fae3c->b, k); E* e = fn_002389a0(g_014dcb38, k); if (e) { if (o) *o = h; h = fn_001684d8(g_014fae3c->b, e->id); } else if (o) *o = h; return h;}
