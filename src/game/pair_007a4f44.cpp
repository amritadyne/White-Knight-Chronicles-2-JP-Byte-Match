#include "wkc2.h"
struct WW; struct W { char z[404]; void* v; }; struct S; struct unk_007a4f44_a0_218; struct S { char z0[536]; unk_007a4f44_a0_218* a536; char z540[464]; u32 a1004; char z1008[24]; bool a1032; char z1033[112408]; bool a113441; char z113442[91624]; bool a205066; char z205067[9]; u32 a205076; };
struct unk_007a4f44_a0_218 { char pad_0[14716]; u32 f_397c; }; 
extern "C" {
void fn_0004dfc8(WW*, void*, u32, int, bool);
static void __attribute__((noinline)) stub_007a3d3c(S* p0, W* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
struct BF { bool b31:1,b30:1,b29:1,b28:1,b27:1,b26:1,b25:1,b24:1,b23:1,b22:1,b21:1,b20:1,b19:1,b18:1,b17:1,b16:1,b15:1,b14:1,b13:1,b12:1,b11:1,b10:1,b9:1,b8:1,b7:1,b6:1,b5:1,b4:1,b3:1,b2:1,b1:1,b0:1; };
#define F ((BF*)&s->a205076)
static inline int gg(bool b) { return b ? 3 : 1; }
static inline int ff(S* s) { if (s->a536->f_397c == 57) return 3; return 1; }
extern "C" int fn_007a4f44(S* s, int a1, int a2, W* w) { void* v = w->v; WW* d = (WW*)w; s->a113441 = 1; if (s->a1032 != 0 && s->a205066 != 0) { stub_007a3d3c(s, w); fn_0004dfc8(d, v, s->a1004, 1, 0); u32 f = s->a205076; u32 h = f & 0x80; if (!(f & 0x40)) { if (!h) { fn_0004dfc8(d, v, 1825, 1, 0); fn_0004dfc8(d, v, 1879, 1, 0); fn_0004dfc8(d, v, 1893, 1, 0); } } } return s->a536->f_397c != 57 ? 1 : 3; }
}
