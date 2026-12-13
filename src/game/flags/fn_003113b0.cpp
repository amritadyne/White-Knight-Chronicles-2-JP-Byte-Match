#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_003102e0(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct unk_003113b0_a0 {
    void* f_0;
    u8 f_4;
};
extern char g_003113b0_0[];
void fn_003113b0(unk_003113b0_a0* a0) {
    ((u16*)(&a0->f_4))[3] = (u16)(0);
    ((u32*)(&a0->f_4))[2] = (u32)(0);
    a0->f_0 = (void*)(g_003113b0_0);
    stub_003102e0((void*)((&a0->f_4)));
}

}
