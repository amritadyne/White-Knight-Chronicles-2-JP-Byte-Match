#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00423ef4(int p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

u32 fn_004240e8(int a0) {
    void* t0;
    t0 = stub_00423ef4((int)(a0));
    return ((u64)(((FIELD(u32, t0, 20) >> 19) & 7) ^ 1) - 1) >> 63;
}

}
