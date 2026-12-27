#include "wkc2.h"
extern "C" { static void __attribute__((noinline)) stub_00882de8(void* a0) { __asm__ volatile ("" : : "r"(a0)); } }
extern "C" void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow));
struct V16 { u32 a[15]; u32 n; void clr() { __builtin_memset(this, 0, 64); } };
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } }; struct D_00882ee4 : Cb { char p[164]; u8 d; char p1[267]; V16 v; char q[4]; u32 a : 1, a2 : 2, b : 1, c : 1, c2 : 27; int e; char y[20]; u16 h, i; D_00882ee4(); virtual ~D_00882ee4(); virtual void k(); };
D_00882ee4::D_00882ee4() { nm("CMenu_Shop_StatueFactory"); a = 0; b = 0; c = 0; e = 0; d = 0; v.clr(); h = 0; i = 0; stub_00882de8(this); }
