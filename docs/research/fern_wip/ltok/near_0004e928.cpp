// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0004e8d0(int p0, int p1, int p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

void* fn_0004e928(int a0, int a1, int a2, int a3, int a4) {
    void* t0;
    t0 = (void*)stub_0004e8d0((int)(a0), (int)(a1), (int)(a2), (int)(a3));
    if ((int)(t0) != (int)(0)) {
        if ((int)((u32)(FIELD(u32, t0, 44)) & 0x70000) == (int)(0)) {
            if ((int)(t0) + 16 != (int)(0)) {
                if ((int)(a4) != (int)(1)) {
                    if ((int)(a4) > (int)(1)) {
                        if ((int)(a4) != (int)(2)) {
                            if ((int)(a4) != (int)(3)) {
                                return (void*)(t0);
                            }
                            FIELD(u32, (char*)t0 + 16, 20) = (u32)(1);
                            return (void*)(t0);
                        }
                        FIELD(u32, (char*)t0 + 16, 20) = (u32)(a4);
                        return (void*)(t0);
                    }
                    if ((int)(a4) != (int)(0)) {
                        return (void*)(t0);
                    }
                    FIELD(u32, (char*)t0 + 16, 20) = (u32)(a4);
                    return (void*)(t0);
                }
                FIELD(u32, (char*)t0 + 16, 20) = (u32)(3);
                return (void*)(t0);
            }
        }
    }
    return (void*)(t0);
}

}
