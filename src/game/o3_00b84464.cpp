extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Cx_00b84464;
struct Df_00b84464 { u32 z[20]; }; extern const Df_00b84464 df0 __asm__("lbl_df"); struct Gz_00b84464 { u32 z[5]; u8* w20; }; extern Gz_00b84464 G __asm__("lbl_G"); extern u8* h0 __asm__("lbl_h0");
struct O_00b84464 { Df_00b84464 d; u32 tab[7]; u32 list[8]; Cx_00b84464* w140; u32 n; u32 w148; inline O_00b84464() : w140(0), w148(0) { } inline void rs() { n = 1; fn_00bc80a0(tab, 255, 28); } inline void init(Cx_00b84464* a, u32 i) { w140 = a; w148 = i; n = 1; fn_00bc80a0(tab, 255, 28); fn_00bc8580(&d, &df0, 80); } };
struct H_00b84464 { Cx_00b84464* w0; O_00b84464 o[8]; u32 tab[8]; u32 list[9]; u32 n; H_00b84464(Cx_00b84464* x); };
H_00b84464::H_00b84464(Cx_00b84464* x) : w0(x) { G.w20 = h0; for (u32 i = 0; i < 8; i++) o[i].init(w0, i); n = 1; fn_00bc80a0(tab, 255, 32); }
// as ._ZN10H_00b84464C1EP11Cx_00b84464 00b84464
