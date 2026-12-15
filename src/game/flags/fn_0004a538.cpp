#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_0004a4cc(void* p0, void* p1, void* p2, float p3, int p4) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); }

struct unk_0004a538_l;
struct unk_0004a538_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    float f_c;
};
struct unk_0004a538_a0 {
    char pad_0[104];
    u32 f_68;
    u32 f_6c;
    u32 f_70;
};
void fn_0004a538(unk_0004a538_a0* a0, float f0, float f1, int a3) {
    unk_0004a538_l l;
    l.f_c = f0;
    l.f_0 = (u32)(a0->f_68);
    l.f_4 = (u32)(a0->f_6c);
    l.f_8 = (u32)(a0->f_70);
    stub_0004a4cc((void*)(a0), (void*)((&a0->f_68)), (void*)((&l)), (float)(f1), (int)(a3));
}

}
