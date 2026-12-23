extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" { void fn_0003511c(void*, void*, int, int); void* fn_00034c08(void*); int fn_00034c10(void*); }
struct O_0005ec04 { O_0005ec04() __asm__("fn_00034bf4"); ~O_0005ec04() __asm__("fn_00034dc8"); char p[16]; };
extern "C" __attribute__((noinline)) void* stub_0005e2ec(void*, void*, int, int, u8) { stub_any(); return 0; }
extern "C" void* fn_0005ec04(void* t, void* n, int a, u8 b) { O_0005ec04 o; fn_0003511c(&o, n, 0, 0); void* d = fn_00034c08(&o); return stub_0005e2ec(t, d, fn_00034c10(&o), a, b); }
// as .fn_0005ec04 0005ec04
