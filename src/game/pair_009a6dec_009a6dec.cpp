#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" { void __attribute__((noinline)) stub_009a5fc8(void* p) { __asm__(""); }
void __attribute__((noinline)) stub_009a6000(void* p) { __asm__(""); } }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int); }
struct M { char c[12]; }; struct S5 { u8 a, b, c, d, e; void z() { a = 0; b = 0; c = 0; d = 0; e = 0; } }; struct S3 { u8 a, b, c; void z() { a = 0; b = 0; c = 0; } }; struct D_009a6dec { int q; M m; S5 a; S3 b; D_009a6dec(); };
D_009a6dec::D_009a6dec() { a.z(); b.z(); stub_009a5fc8(&m); stub_009a6000(this); }
