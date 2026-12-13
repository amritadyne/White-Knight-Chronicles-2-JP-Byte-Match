#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_001bc1ec(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_001bc3a8_a0 {
    char pad_0[48];
    u32 f_30;
};
int fn_001bc3a8(unk_001bc3a8_a0* a0, int a1) {
    u32 t0 = stub_001bc1ec(a0, a1);
    u16 v;
    if (t0 != 0) v = (t0 - a0->f_30) / 56;
    else v = 0xffff;
    return v;
}
}
