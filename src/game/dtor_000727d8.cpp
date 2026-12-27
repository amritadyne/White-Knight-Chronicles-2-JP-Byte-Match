extern "C" void stub_any();
#include "wkc2_ref.h"

struct O_000727d8 { O_000727d8() __asm__("fn_00034bf4"); ~O_000727d8() __asm__("fn_00034dc8"); char p[16]; };
extern "C" { u8 fn_00034eb0(void*); u8 fn_0003511c(void*, void*, void*, int); int fn_00034c10(void*); void fn_00034d48(void*); }
extern "C" u8 __attribute__((noinline)) stub_00072698(void*, void*, u32) { stub_any(); return 0; }
extern void* G_n;
extern "C" int fn_000727d8(void* a) { int r = 0; if (!fn_00034eb0(G_n)) return r; O_000727d8 o; char b[8192]; if (fn_0003511c(&o, G_n, b, 8192)) { int n = fn_00034c10(&o); fn_00034d48(&o); r = stub_00072698(a, b, n); } return r; }
// as .fn_000727d8 000727d8
