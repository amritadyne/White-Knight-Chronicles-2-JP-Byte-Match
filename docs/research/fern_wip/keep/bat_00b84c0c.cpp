#include "wkc2.h"
extern "C" void stub_any();
extern "C" { void fn_00b82604(); void fn_00b82608(); void fn_00b826fc(); void fn_00b82818(); void fn_00b8290c(); void fn_00b829c0(); void fn_00b82aa4(); }
typedef void (*Fn)();
struct O { u32 z[19]; u8 p76; u32 tab[7]; u32 list[8]; u32 w140, n, w148; inline void mark(u8 i) {  } };
struct H { u8 z; O o[8]; u32 tab[8]; u32 list[9]; int n; inline void mark(s8 i) {  } };
struct Gg { u32 z[2]; int a; O* b; bool c; }; extern Gg g __asm__("lbl_G");
static inline void set(O* o, s8 a, u8 c) { g.b = o; g.a = a; g.c = c; }
static inline void set2(s8 a, O* o, u8 c) { g.c = c; g.a = a; g.b = o; }
extern const Fn t2[7] __asm__("lbl_01367d04"); extern "C" void* fn_00bc80a0(void*, int, u32);
void f(H* h) { for (u32 i = 1; i < h->n; i++) { O& o = h->o[h->list[i]]; u32 a = o.w148; u32 c = o.w140; g.b = &o; g.c = c; g.a = a; for (u32 j = 1; j < o.n; j++) t2[o.list[j]](); o.n = 1; fn_00bc80a0(o.tab, 255, 28); } h->n = 1; fn_00bc80a0(h->tab, 255, 32); }
// as ._Z1fP1H 00b84c0c
