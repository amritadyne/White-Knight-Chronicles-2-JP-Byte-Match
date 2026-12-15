#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00ac8310(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

struct unk_00ac8550_a0 {
    void* f_0;
    char pad_4[60];
    void* f_40;
};
struct unk_00ac8550_a2 {
    char pad_0[60];
    void* f_3c;
};
extern char g_00ac8550_0[];
void fn_00ac8550(unk_00ac8550_a0* a0, int a1, unk_00ac8550_a2* a2) {
    stub_00ac8310((void*)(a0), (int)(a1));
    a0->f_40 = (void*)(a2);
    a0->f_0 = (void*)(g_00ac8550_0);
    if ((int)(a2) != (int)(0)) {
        a2->f_3c = (void*)(a0);
    }
}

}
