#include "wkc2.h"
#include "wkc2.h"
struct S { char z[24]; void* h; }; extern "C" u8 fn_005702f4(void*, u32);
extern "C" { static u8 __attribute__((noinline)) stub_005637e0(S* p0) { u8 r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; } }
extern "C" u32 fn_00563890(S* s) { if (!stub_005637e0(s)) return 1; u32 n = 0; for (int i = 0; i != 16; i++) if (fn_005702f4(s->h, i) == 1) n++; return n; }
