#include "wkc2.h"
extern "C" { void fn_00561e10(void*, u32); void fn_0056f254(void*); } struct R { u32 z[10]; R(u32 a) { fn_00561e10(this, a); } ~R() { fn_0056f254(this); } }; extern "C" { int fn_005a6cfc(); u32 fn_0056fc44(R*, int); } extern "C" static u32 __attribute__((noinline, pure)) stub_0054bb50(u32 p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

extern "C" {
extern "C" u32 fn_0054ccd4(u32 s) { R r(stub_0054bb50(s)); return fn_0056fc44(&r, fn_005a6cfc()); }
}
