extern "C" void stub_any();
#include "wkc2.h"
struct R { u32 b; int y; u32 e; u32 c; int z[4]; u32 g; u32 h; void fr(u32 n) { if (g == 0 || h < n) __asm__ volatile ("tw 31,1,1"); c += n; if (c == e) c = b; g = 0; h = 0; } }; struct W { R* r; int y; u32 a8; u32 a12; u32 a16; };
void f(W* w) { if (w->a12 < w->a16) __asm__ volatile ("tw 31,1,1"); w->r->fr(w->a16 - w->a8); }
// as ._Z1fP1W 00b3f340
