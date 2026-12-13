#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00594394(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

struct rec_0059575c { char d[8]; };
struct arr_0059575c { rec_0059575c r[80]; };
void fn_0059575c(arr_0059575c* a0, arr_0059575c* a1) {
    for (u32 i = 0; i < 80; i++) stub_00594394(&a0->r[i], &a1->r[i]);
}

}
