extern "C" void stub_any();
#include "wkc2_ref.h"

struct X_00567000 { char p[16]; X_00567000() __asm__("fn_00556538"); X_00567000(const X_00567000&); ~X_00567000() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" X_00567000 __attribute__((noinline)) stub_00563dcc(void*, u16) { return X_00567000(); }
extern "C" void __attribute__((noinline)) stub_00566f34(void* p0, X_00567000* p1, void* p2) { stub_any(); }
extern "C" void fn_00567000(void* t, u16 k, void* u) { X_00567000 x = stub_00563dcc(t, k); if (fn_0055b318(&x)) stub_00566f34(t, &x, u); }
// as .fn_00567000 00567000
