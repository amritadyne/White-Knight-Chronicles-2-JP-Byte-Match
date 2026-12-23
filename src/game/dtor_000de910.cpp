#include "wkc2.h"

void operator delete(void* p) throw() __asm__("fn_01056574");
extern "C" void stub_any();
extern "C" void fn_0002b48c(void*, int);
extern "C" void __attribute__((noinline)) stub_000de614(void* p0) { stub_any(); }
extern "C" void fn_00bc3740(void*);
struct Res { void* p; Res() { p = 0; } ~Res() { if (p) { fn_00bc3740(p); p = 0; } } };
struct D_000de910 { Res r; char p[72]; char m[8]; D_000de910(); };
D_000de910::D_000de910() { fn_0002b48c(m, 2); stub_000de614(this); }
// as ._ZN10D_000de910C1Ev 000de910
