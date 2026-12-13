#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_008d8ea4(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
void fn_00bc8bd0(void*);

struct unk_008d8f80_a0 {
    char pad_0[4008];
    u32 f_fa8;
    u32 f_fac;
    char pad_fb0[20];
    u8 f_fc4;
    char pad_fc5[11];
    u32 f_fd0;
    u32 f_fd4;
};
void fn_008d8f80(unk_008d8f80_a0* a0) {
    fn_00bc8bd0((void*)(a0));
    a0->f_fd4 = (u32)(0);
    a0->f_fa8 = (u32)(0);
    a0->f_fc4 = (u8)(0);
    a0->f_fac = (u32)(0);
    a0->f_fd0 = (u32)(0);
    stub_008d8ea4((void*)(a0));
}

}
