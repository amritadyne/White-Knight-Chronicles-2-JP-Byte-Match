#include "wkc2.h"

extern "C" {

void fn_00041c84(void*, void*);
void fn_00042d9c(void*);
void fn_00042dd8(void*, void*, int);
void fn_000430e4(void*);
static void __attribute__((noinline)) stub_0063a2ac(void* p0) { __asm__ volatile ("" : : "r"(p0)); }

struct unk_0063a604_g2f80;
struct unk_0063a604_g2f80 {
    void* f_0;
};
struct unk_0063a604_a0 {
    char pad_0[8];
    u32 f_8;
};
extern unk_0063a604_g2f80 g_0063a604_0;
extern char g_0063a604_1[];
int fn_0063a604(unk_0063a604_a0* a0, void* a1, u32 a2) {
    char l[3792] __attribute__((aligned(8)));
    if ((int)(a1) != (int)(0)) {
        if ((int)(a2) == (int)(0)) {
            return (int)(0);
        }
        stub_0063a2ac((void*)(a0));
        (&g_0063a604_0)->f_0 = (void*)(a0);
        fn_000430e4((void*)((&l)));
        fn_00041c84((void*)((&l)), (void*)(g_0063a604_1));
        fn_00042dd8((void*)((&l)), (void*)(a1), (int)((int)a2));
        fn_00042d9c((void*)((&l)));
        a0->f_8 = (u32)((u32)(a0->f_8) | 0x80000000);
        return (int)(1);
    }
    return (int)(0);
}

}
