extern "C" void stub_any();
#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" u8 __attribute__((noinline)) stub_0056a844(void*, void*, X*, X*, void*, void*) { stub_any(); return 0; }
extern "C" X __attribute__((noinline)) stub_00563dcc(void*, u16) { return X(); }
extern "C" int fn_0056b5c0(void* t, void* a, u16 a1, u16 a2, void* e, void* g) { X x = stub_00563dcc(t, a1); if (fn_0055b318(&x)) { X y = stub_00563dcc(t, a2); int r = 0; if (fn_0055b318(&y)) r = stub_0056a844(t, a, &x, &y, e, g); return r; } return 0; }
// as .fn_0056b5c0 0056b5c0
