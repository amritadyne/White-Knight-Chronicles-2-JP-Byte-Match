#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" void* fn_00bc2f10(void*, const void*, u32);
extern "C" { extern u32 g_any;
void __attribute__((noinline)) stub_0086b928(void* a) { fn_00bc2f10(0, 0, 0); }
}

extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct Cb { char n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc8af0(n, s, 32); z = 0; } };
struct V16 { u32 a[15]; u32 n; void clr() { __builtin_memset(a, 0, 60); n = 0; } };
struct M { char c[1204]; M() __asm__("fn_0083ba80"); ~M() __asm__("fn_0083b3c4"); }; struct D_0086c170 : Cb { char p[164]; M m; V16 v; int z; u32 b : 1, c : 31; D_0086c170(); virtual ~D_0086c170(); virtual void k(); };
D_0086c170::D_0086c170() { nm("CMenu_Shop_KnightColor"); b = 0; v.clr(); stub_0086b928(this); }
