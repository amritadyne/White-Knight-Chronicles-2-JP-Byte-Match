#include "wkc2.h"
#include "wkc2.h"
struct Q { u16 bits[4]; char b[64]; u32 k; }; struct WW { char z[856804]; Q q; }; struct Gg { char z[128]; WW* w; }; extern Gg* g_014a54b8; struct S { int z[3]; void* h; }; extern "C" { void fn_00575c18(void*, u32); void fn_00577834(void*, void*, int); void fn_00570088(void*, u32, bool); }
extern "C" void fn_005878bc(S* s) { void* h = s->h; Q* q = &g_014a54b8->w->q; fn_00575c18(h, q->k); fn_00577834(h, q->b, 32); for (u32 i = 0; i < 64; i++) fn_00570088(h, i, (q->bits[i / 16] >> (i % 16)) & 1); }
