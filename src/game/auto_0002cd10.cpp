#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0002d27c(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_0002d2e8_a0 {
    char pad_0[4];
    u32 f_4;
};
void* fn_0002d2e8(unk_0002d2e8_a0* a0, void* a1) {
    if (a0->f_4 != 0) return (void*)(a0->f_4 * stub_0002d27c(a0, a1));
    return 0;
}

}
