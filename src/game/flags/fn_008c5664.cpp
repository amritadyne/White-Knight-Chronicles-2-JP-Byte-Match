#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_008c5564(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
void fn_00bc80a0(void*, int, int);

struct unk_008c5664_a0 {
    char pad_0[20];
    u8 f_14;
    char pad_15[259];
    u32 f_118;
    u32 f_11c;
};
void fn_008c5664(unk_008c5664_a0* a0) {
    stub_008c5564((void*)(a0));
    a0->f_118 = (u32)(0);
    fn_00bc80a0((void*)((&a0->f_14)), (int)(0), (int)(256));
    a0->f_11c = (u32)((u32)(a0->f_11c) & 0x1fffffff);
}

}
