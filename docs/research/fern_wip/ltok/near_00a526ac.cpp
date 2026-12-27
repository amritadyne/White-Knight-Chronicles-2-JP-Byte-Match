// flags -O2
#include "wkc2.h"

extern "C" {

static bool __attribute__((noinline)) stub_00a5265c(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_00a526ac_a0 {
    char pad_0[120];
    u32 f_78;
};
int fn_00a526ac(unk_00a526ac_a0* a0) {
    int t0;
    void* v0;
    if ((int)(a0->f_78) == (int)(0)) {
        return (int)(0);
    }
    v0 = (void*)(a0->f_78);
    t0 = stub_00a5265c((void*)(v0));
    return (int)((u32)(v0) & (u32)((int)(__builtin_abs((int)((u32)(t0) ^ 0x1)) + -1) >> 31));
}

}
