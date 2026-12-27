#include "wkc2.h"
extern "C" void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow));
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } }; struct D_0087a8d0 : Cb { char g[80]; int f116; char g1[64]; u32 a : 1, k0 : 4, b : 1, k1 : 2, c : 1, k2 : 1, d : 1, e : 1, f : 1, k3 : 19; char g2[144]; int f332; D_0087a8d0(); virtual ~D_0087a8d0(); virtual void k(); };
D_0087a8d0::D_0087a8d0() { nm("CMenu_Shop_Recipe"); f332 = 0; a = 0; b = 0; c = 0; d = 0; e = 0; f = 0; f116 = 0; }
