#include "wkc2.h"
extern "C" {


static void __attribute__((noinline)) stub_00882844(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct unk_008828b4_a0 {
    char pad_0[104];
    u16 f_64;
    u16 f_66;
    u16 f_68;
    u16 f_6a;
    char pad_6c[432];
    u32 f_cc;
};
extern "C" u32 fn_008828b4(unk_008828b4_a0* a0) {
    stub_00882844((void*)(a0));
    if ((u32)(a0->f_cc) <= (u32)(10)) {
        a0->f_66 = (u16)(a0->f_cc);
        a0->f_64 = (u16)(2);
        a0->f_68 = (u16)(2);
        a0->f_6a = (u16)(a0->f_cc);
        return (int)(1);
    }
    a0->f_66 = (u16)(10);
    a0->f_6a = (u16)(a0->f_cc);
    a0->f_64 = (u16)(2);
    a0->f_68 = (u16)(2);
    return (int)(1);
}
}
