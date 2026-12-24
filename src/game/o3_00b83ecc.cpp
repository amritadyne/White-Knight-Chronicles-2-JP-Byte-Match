extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { void fn_00b82604(); void fn_00b82608(); void fn_00b826fc(); void fn_00b82818(); void fn_00b8290c(); void fn_00b829c0(); void fn_00b82aa4(); }
typedef void (*Fn)();
struct O_00b83ecc { u32 z[19]; void* p76; u32 tab[7]; u32 list[8]; u32 w140, n, w148; inline void mark(u32 i) {  } };
struct H_00b83ecc { u32 z; O_00b83ecc o[8]; u32 tab[8]; u32 list[9]; u32 n; inline void mark(u32 i) {  } };
struct Gg_00b83ecc { u32 z[2]; u32 a; O_00b83ecc* b; u32 c; }; extern Gg_00b83ecc g __asm__("lbl_G");
static inline void set(O_00b83ecc* o, u32 a, u32 c) { g.b = o; g.a = a; g.c = c; }
static inline void set2(u32 a, O_00b83ecc* o, u32 c) { g.a = a; g.b = o; g.c = c; }
static const Fn tb[] = { fn_00b82604, fn_00b82608, fn_00b826fc, fn_00b82818, fn_00b8290c, fn_00b829c0 };
static inline void go(const O_00b83ecc& o) { g.b = (O_00b83ecc*)&o; u32 a = o.w148; u32 c = o.w140; g.a = a; g.c = c; for (int i = 0; i < 6; i++) if (tb[i] != fn_00b82aa4) tb[i](); }
void f_00b83ecc(H_00b83ecc* h) { for (u32 i = 0; i < 8; i++) go(h->o[i]); }
// as ._Z10f_00b83eccP10H_00b83ecc 00b83ecc
