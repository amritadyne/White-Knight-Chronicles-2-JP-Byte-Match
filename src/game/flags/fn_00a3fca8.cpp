#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a3fc2c(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00a3fca8_a0 {
    u32 f_0;
    u32 f_4;
};
void* fn_00a3fca8(unk_00a3fca8_a0* a0) {
    void* t0;
    int v4;
    if ((int)(a0) != (int)(0)) {
        if ((int)(a0->f_0) != (int)(0)) {
            t0 = stub_00a3fc2c((void*)(a0));
            if ((int)(t0) == (int)(0)) {
                a0->f_0 = (u32)(t0);
            } else {
                return (void*)(t0);
            }
        }
        a0->f_4 = (u32)(0);
        v4 = (int)(0);
    } else {
        v4 = (int)(100);
    }
    return (void*)(v4);
}

}
