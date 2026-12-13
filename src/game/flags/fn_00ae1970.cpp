#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00ae1940(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_00ae1970_a0 {
    char pad_0[16];
    u8 f_10;
};
int fn_00ae1970(unk_00ae1970_a0* a0) {
    int t0;
    t0 = stub_00ae1940((void*)((&a0->f_10)), (int)(4));
    return (int)(t0);
}

}
