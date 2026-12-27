#include "wkc2.h"
extern "C" { float fn_005a2b20(float); int fn_00bc59b0(int); static __attribute__((noinline)) int stub_0059a0f4(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } struct R { u8 on; char p[21]; short base; short factor; };
extern "C" short fn_0059eba8(R** a0, short n) { R* p = *a0; if (p->on != 0) return 0; int t = stub_0059a0f4(a0); if (t != (int)70728624U && t != (int)2341473281U) return 0; return p->base + fn_00bc59b0(n) * fn_005a2b20(p->factor); } }
