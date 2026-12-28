#include "wkc2.h"
extern "C" static u32 __attribute__((noinline)) stub_009ae568(void* p0) { u32 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
 extern "C" u32 fn_00bccce0(int);
extern "C" {
extern "C" float fn_009ae650(void* s, int neg) { u32 n; if ((n = stub_009ae568(s)) == 0) return 0.0f; int r = (u32)fn_00bccce0(0) % n; float f = (float)r; if (neg) { int i = (int)f; int d = i - i / 8388607 * 8388607; f = (float)d / 8388607.0f; } return f; }
}
