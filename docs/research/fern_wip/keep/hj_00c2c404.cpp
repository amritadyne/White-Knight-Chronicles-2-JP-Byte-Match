#include "wkc2.h"
struct K { void* a; u32 b, c; K(int) __asm__("fn_0002b48c"); };
extern "C" void fn_0002b8ec(K, void*, u32);
struct En { u32 v; u32 k; u16 nx; u16 pv; void lnk(u16 a, u16 b) { pv = a; nx = b; } void set(u32 a, int kk, int c, int e) { pv = c; nx = e; v = a; k = kk; } void clr() { pv = 0; nx = 0; } void init(u32 d) { v = d; k = 0; nx = 0; pv = 0; } };
struct Bl { En* d; };
struct Li { u16 hd, tl, n; void clear() { n = 0; tl = 0; hd = 0; } void clr1() { hd = 0; tl = 0; n = 0; } };
struct Ta : Li { Li f; Bl* b; u32 ex; u8 id; u8 q; u16 cap; u32 df; void reset() { f.clear(); clear(); cap = 0; } void close() { if (b) { En* p = b->d; for (u32 i = 0; i < cap; i++, p++) { p->init(df); } if (b->d) fn_0002b8ec(K(id), b->d, (cap * 14) & ~1); b = 0; } ex = 0; f.clr1(); cap = 0; clear(); } };
struct T { u32 v; Ta t; };
extern "C" void fn_00c2c404(T* p) { p->t.close(); }