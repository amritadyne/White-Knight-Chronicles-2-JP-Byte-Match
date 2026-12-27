extern "C" void stub_any();
#include "wkc2_ref.h"

extern "C" void fn_00035ad4(u32);
extern "C" void __attribute__((noinline)) stub_004cf620(void* p0, int p1) { stub_any(); }
extern "C" __attribute__((noinline)) void stub_004cf5bc(void*, int) { stub_any(); }
struct T_004cffc0 { char p[60]; Ref<2> r; int x; int h; u8 a, b; };
extern "C" void fn_004cffc0(T_004cffc0* t) { if (t->h != -1) { fn_00035ad4(t->h); t->h = -1; } t->r.free(); t->a = 0; t->b = 0; stub_004cf620(t, 0); stub_004cf5bc(t, 0); }
// as .fn_004cffc0 004cffc0
