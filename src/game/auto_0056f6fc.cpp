#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_0056febc(void* p0, void* p1, u8 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

struct unk_0056fed4_a0_0;
struct unk_0056fed4_a0_0 {
    u8 f_0;
};
struct unk_0056fed4_a0 {
    unk_0056fed4_a0_0* f_0;
};
void fn_0056fed4(unk_0056fed4_a0* a0, u8 a1) {
    int v0;
    a0->f_0->f_0 = (u8)(a1);
    for (v0 = 0; v0 < 48; v0++) {
        stub_0056febc((void*)(a0), (void*)((int)(v0) * 1), (u8)(a1));
    }
}

}
