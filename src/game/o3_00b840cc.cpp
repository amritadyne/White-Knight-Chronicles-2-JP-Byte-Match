extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
extern "C" { void* fn_00bc8580(void*, const void*, unsigned long); void* fn_00bc80a0(void*, int, unsigned long); }
struct D8_00b840cc { u32 x[20]; }; extern const D8_00b840cc df __asm__("lbl_011be4a4");
struct Tx_00b840cc { D8_00b840cc d; u8 u[28]; u8 y[32]; void* gc; u32 en; u32 i; inline void rs() { fn_00bc80a0(u, 255, 28); fn_00bc8580(&d, &df, 80); } inline void in(void* c, u32 k) { gc = c; i = k; en = 1; rs(); } };
struct T_00b840cc { void* c; Tx_00b840cc a[8]; u8 h[68]; u32 w1288; };
void f_00b840cc(T_00b840cc* t) { for (int i = 0; i < 8; i++) t->a[i].in(t->c, i); t->w1288 = 1; fn_00bc80a0(t->h, 255, 32); }
// as ._Z10f_00b840ccP10T_00b840cc 00b840cc
