#include "wkc2.h"

struct Record { char p[14]; u16 a; union { u32 w; struct { u32 h : 16; u32 f : 10; u32 lo : 6; }; struct { u32 k0 : 10, k1 : 22; }; }; char q[8]; }; struct Manager { char p[2880]; void* heap; char q[16]; Record* recs; u16 count; u16 cur; char r[40]; u32 total; }; extern Manager* g_0042c4b4_0; extern "C" { int fn_00041b4c(void*); void* fn_0037a39c(void*, int); void* fn_00031c3c(void*, u32, int, int); void fn_00bc2f30(void*, int, u32);
static inline void init(Record* r) { r->h = 0; r->a = 0; r->f = 10; }
extern "C" int fn_0042c4b4(void* args) { int count = fn_00041b4c(args); void* h = fn_0037a39c(g_0042c4b4_0->heap, 0); u32 size = count * sizeof(Record); Record* p = (Record*)fn_00031c3c(h, size, 16, 0); g_0042c4b4_0->total += size; if (!p) return 0; fn_00bc2f30(p, 0, size); for (int i = 0; i != count; i++) init(&p[i]); g_0042c4b4_0->count = count; g_0042c4b4_0->recs = p; g_0042c4b4_0->cur = 0; return 1; } }

