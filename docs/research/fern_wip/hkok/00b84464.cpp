extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { void* fn_00bc8580(void*, const void*, u32); void* fn_00bc80a0(void*, int, u32); }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct Cx;
struct Df { u32 z[20]; }; extern const Df df0 __asm__("lbl_df"); struct Gz { u32 z[5]; u8* w20; }; extern Gz G __asm__("lbl_G"); extern u8* h0 __asm__("lbl_h0");
struct O { Df d; u32 tab[7]; u32 list[8]; Cx* w140; u32 n; u32 w148; inline O() : w140(0), w148(0) { } inline void rs() { n = 1; fn_00bc80a0(tab, 255, 28); } inline void init(Cx* a, u32 i) { w140 = a; w148 = i; n = 1; fn_00bc80a0(tab, 255, 28); fn_00bc8580(&d, &df0, 80); } };
struct H { Cx* w0; O o[8]; u32 tab[8]; u32 list[9]; u32 n; H(Cx* x); };
H::H(Cx* x) : w0(x) { G.w20 = h0; for (u32 i = 0; i < 8; i++) o[i].init(w0, i); n = 1; fn_00bc80a0(tab, 255, 32); }

// as ._ZN1HC1EP2Cx 00b84464
