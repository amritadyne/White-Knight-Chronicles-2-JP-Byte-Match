#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00152298(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct rec_00152388 { char d[368]; };
struct arr_00152388 { rec_00152388 r[16]; };
int fn_00152388(arr_00152388* a0, u32 a1) {
    if (a1 > 15) return 1;
    return stub_00152298(a0, &a0->r[a1]);
}

}
