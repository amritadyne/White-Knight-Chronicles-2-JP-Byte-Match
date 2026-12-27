#include "wkc2.h"
extern "C" { extern u32 g_any; void __attribute__((noinline)) stub_00674aac(void* a) { g_any++; } void fn_00bc2f10(void*, const void*, int) __attribute__((nothrow)); }
struct V16 { u32 a[15]; u32 n; void clr() { __builtin_memset(this, 0, 64); } };
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc2f10(n, s, 32); z = 0; } }; struct D_006752ec : Cb { char p[84]; u8 d; char p1[7]; V16 v; char q[4]; u32 b : 1, c : 31; int e; D_006752ec(); virtual ~D_006752ec(); virtual void k(); };
D_006752ec::D_006752ec() { nm("CMenu_MainMenu_Statue"); 
b = 0;
e = 0;
d = 0;
v.clr(); stub_00674aac(this); }
