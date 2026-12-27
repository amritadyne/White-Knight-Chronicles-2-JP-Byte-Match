#include "wkc2.h"
extern "C" void* fn_00bc2f10(void*, const void*, int) __attribute__((nothrow)); extern "C" void* fn_00bc80a0(void*, int, u32) __attribute__((nothrow)); extern "C" void* fn_00bc2f30(void*, int, u32) __attribute__((nothrow)); extern "C" void fn_00046278(void*) __attribute__((nothrow));
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc2f10(n, s, 32); z = 0; } };
struct D_0079ba08 : Cb { char g[96416]; bool a, b, c; char g1[15]; s16 d; char m[36864]; char m1[2048]; bool m2[128]; char g2[8344]; s16 e; char g3[2]; s16 h, i; D_0079ba08(); virtual ~D_0079ba08(); virtual void k(); };
struct G { G() {} signed char p[20]; void* q; }; extern G g_0150a9b0;
D_0079ba08::D_0079ba08() { g_0150a9b0.q = this; nm("CMenu_GeoNet_GuildBBS"); b = 0; a = 0; e = 1; h = 0; d = 0; i = 0; fn_00bc2f30(m, 0, 36864); fn_00bc2f30(m1, 0, 2048); fn_00bc2f30(m2, 0, 128); c = 0;}
