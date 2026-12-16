#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_0002d350(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static int __attribute__((noinline)) stub_0002d4ec(void* p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

struct unk_0002d5e4_a0 {
    char pad_0[36];
    u32 f_24;
};
int fn_0002d5e4(unk_0002d5e4_a0* a0) {
    u32 v11;
    int v12;
    u32 v13;
    if ((int)(a0->f_24) != (int)(0)) {
        v11 = (u32)(a0->f_24);
        do {
            stub_0002d4ec((void*)(a0), (void*)(v11 + 16), (int)(1));
            v13 = (u32)(FIELD(u32, v11, 0));
            stub_0002d350((void*)(v11));
            v11 = (u32)(v13);
            v12 = (int)(v13);
        } while ((int)(v12) != (int)(0));
        a0->f_24 = (u32)(v12);
    }
    return (int)(1);
}

}
