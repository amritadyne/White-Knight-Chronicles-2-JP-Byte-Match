#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00141a78(int p0, int p1, int p2, int p3) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }

int fn_00141bbc(int a0, int a1, int a2, int a3, int a4) {
    void* t0;
    t0 = stub_00141a78((int)(a0), (int)(a1), (int)(a2), (int)(0));
    if ((int)(t0) != (int)(0)) {
        if ((int)(FIELD(u32, t0, 8)) != (int)(a3)) {
            return (int)(0);
        }
        FIELD(u32, t0, 20) = (u32)((u32)(a4) & 0xff);
        return (int)(1);
    }
    return (int)(0);
}

}
