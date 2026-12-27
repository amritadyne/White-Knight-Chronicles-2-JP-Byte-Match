// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_004129fc(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

void* fn_00412b40(int a0, int a1, int a2, float f0, int a4) {
    void* t0;
    t0 = (void*)stub_004129fc((int)(a0), (int)(a1));
    if ((int)(t0) != (int)(0)) {
        if ((int)(a4) != (int)(0)) {
            FIELD(u8, t0, 52) = (u8)(1);
            FIELD(u32, t0, 44) = (u32)(a2);
            FIELD(float, t0, 48) = f0;
            FIELD(u8, t0, 0) = (u8)(1);
            return (void*)(t0);
        }
        if ((int)(FIELD(u8, t0, 0)) != (int)(0)) {
            FIELD(u8, t0, 52) = (u8)(1);
            FIELD(u32, t0, 44) = (u32)(a2);
            FIELD(float, t0, 48) = f0;
            FIELD(u8, t0, 0) = (u8)(1);
            return (void*)(t0);
        }
        return (void*)(t0);
    }
    return (void*)(t0);
}

}
