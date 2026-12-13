#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_008c15f0(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct unk_008c165c_a0_10c;
struct unk_008c165c_a0_10c {
    char pad_0[4376];
    u64 f_1118;
};
struct unk_008c165c_a0 {
    char pad_0[268];
    unk_008c165c_a0_10c* f_10c;
};
struct unk_008c165c_a1 {
    char pad_0[4];
    u32 f_4;
};
int fn_008c165c(unk_008c165c_a0* a0, unk_008c165c_a1* a1) {
    if ((int)(a1->f_4) != (int)(861)) {
        return (int)(0);
    }
    stub_008c15f0((void*)(a0->f_10c));
    a0->f_10c->f_1118 = (u64)(((((unsigned long long)(((((unsigned long long)(a0->f_10c->f_1118) << 32) | ((unsigned long long)(a0->f_10c->f_1118) >> 32)) & 0x7fffffffffffffffULL)) << 32) | ((unsigned long long)(((((unsigned long long)(a0->f_10c->f_1118) << 32) | ((unsigned long long)(a0->f_10c->f_1118) >> 32)) & 0x7fffffffffffffffULL)) >> 32)) & 0xffffffffffffffffULL));
    return (int)(0);
}

}
