#include "wkc2.h"
#include "wkc2.h"
extern "C" { void* fn_00bc8580(void*, const void*, unsigned long); void* fn_00bc80a0(void*, int, unsigned long); }
struct D8_00b847c4 { u32 x[20]; }; extern const D8_00b847c4 df __asm__("lbl_011be4a4");
struct Cx_00b847c4; struct Dx_00b847c4; struct St_00b847c4 { u32 z; };
struct Gm_00b847c4 { u32 x[5]; Dx_00b847c4* p20; inline void s(Dx_00b847c4* q) { p20 = q; } }; extern Gm_00b847c4 gm __asm__("lbl_01551b58"); static inline Gm_00b847c4* gg() { return &gm; } extern u32 gv __asm__("lbl_01551ac4");
struct Tx_00b847c4 { D8_00b847c4 d; u8 u[28]; u8 y[32]; void* gc; u32 en; u32 i; inline Tx_00b847c4() { gc = 0; i = 0; } inline void rs() { fn_00bc80a0(u, 255, 28); fn_00bc8580(&d, &df, 80); } inline void in(void* c, u32 k) { gc = c; i = k; en = 1; rs(); } };
struct Bs_00b847c4 { void* c; inline Bs_00b847c4(void* p) : c(p) { gg()->p20 = (Dx_00b847c4*)gv; } };
struct T_00b847c4 : Bs_00b847c4 { Tx_00b847c4 a[8]; u8 h[68]; u32 w1288; inline void rs() { for (int i = 0; i < 8; i++) a[i].in(c, i); w1288 = 1; fn_00bc80a0(h, 255, 32); } T_00b847c4(void* p); };
T_00b847c4::T_00b847c4(void* p) : Bs_00b847c4(p) { rs(); }
// as ._ZN10T_00b847c4C1EPv 00b847c4
