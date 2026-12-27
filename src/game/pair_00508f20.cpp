#include "wkc2.h"
extern "C" { static u8 __attribute__((noinline)) stub_005088c8(void* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } } struct T { int z; }; struct S { char p[288]; T t; char q[1188]; u64 a : 33, f : 1, b : 30; }; extern "C" void fn_0050b91c(void*); extern "C" void fn_0050aa24(void*);
extern "C" void fn_00508f20(S* s) { if (!(int)s->f) return; T* t = &s->t; if (stub_005088c8(s)) { fn_0050b91c(t); fn_0050aa24(t); } }
