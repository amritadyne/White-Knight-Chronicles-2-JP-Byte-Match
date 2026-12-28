#include "wkc2.h"
struct E { u32 a, b; }; extern "C" { int fn_0003f9e4(E*); void fn_0003fab4(void* p0, int p1); }
extern "C" {
extern "C" int fn_00336530(E* s, int n) { int m = 0; for (int i = 0; i < n - 1; i++) m |= 1 << fn_0003f9e4(s++); fn_0003fab4((void*)(s), (int)((void*)((m)))); return 1; }
}
