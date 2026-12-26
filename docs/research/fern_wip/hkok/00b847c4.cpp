#include "wkc2.h"
#include "wkc2.h"
extern "C" { void* fn_00bc8580(void*, const void*, unsigned long); void* fn_00bc80a0(void*, int, unsigned long); }
struct D8 { u32 x[20]; }; extern const D8 df __asm__("lbl_011be4a4");
struct Cx; struct Dx; struct St { u32 z; };
struct Gm { u32 x[5]; Dx* p20; inline void s(Dx* q) { p20 = q; } }; extern Gm gm __asm__("lbl_01551b58"); static inline Gm* gg() { return &gm; } extern u32 gv __asm__("lbl_01551ac4");
struct Tx { D8 d; u8 u[28]; u8 y[32]; void* gc; u32 en; u32 i; inline Tx() { gc = 0; i = 0; } inline void rs() { fn_00bc80a0(u, 255, 28); fn_00bc8580(&d, &df, 80); } inline void in(void* c, u32 k) { gc = c; i = k; en = 1; rs(); } };
struct Bs { void* c; inline Bs(void* p) : c(p) { gg()->p20 = (Dx*)gv; } };
struct T : Bs { Tx a[8]; u8 h[68]; u32 w1288; inline void rs() { for (int i = 0; i < 8; i++) a[i].in(c, i); w1288 = 1; fn_00bc80a0(h, 255, 32); } T(void* p); };
T::T(void* p) : Bs(p) { rs(); }
// as ._ZN1TC1EPv 00b847c4
