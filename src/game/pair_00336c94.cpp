#include "wkc2.h"
struct AG { u32 a, b; };
extern "C" int fn_0003f9e4(AG*);
extern "C" float fn_0003fa18(AG*);
extern "C" const char* fn_0003faac(AG*);
extern "C" int fn_0003fab4(AG*, int);
extern "C" void fn_00bc2f30(void*, int, u32);
extern "C" int fn_000704cc(u32, u32, int);
extern "C" static void __attribute__((noinline)) stub_00336b80(int* p0, int p1, int p2, u32 p3, u32 p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); }
extern "C" int fn_00336c94(AG* a, int n) { int x = fn_0003f9e4(a++); int y = fn_0003f9e4(a++); int z = fn_0003f9e4(a++); int b[128]; fn_00bc2f30(b, 0, 512); n -= 3; if (z) { for (int i = 0; i != n; i++) b[i] = fn_000704cc(x, y, 0); } else stub_00336b80(b, 128, 0, x, y); { int* p = b; for (u32 i = 0; i < (u32)n; i++, p++) { fn_0003fab4(a++, *p); } } return 1; }
