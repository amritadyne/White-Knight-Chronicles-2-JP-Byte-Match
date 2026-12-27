// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00082bdc(int p0) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

void* fn_00083080(int a0, int a1) {
    void* t0;
    t0 = (void*)stub_00082bdc((int)(a1));
    if ((int)(t0) == (int)(0)) {
        return (void*)(0);
    }
    if ((int)(a0) != (int)(FIELD(u32, t0, 8))) {
        return (void*)(0);
    }
    return (void*)(t0);
}

}
