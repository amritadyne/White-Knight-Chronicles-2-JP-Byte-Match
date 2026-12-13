#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00280224(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct rec_002802a4 { char d[1136]; };
rec_002802a4* fn_002802a4(rec_002802a4* a0, int a1) {
    if ((u8)stub_00280224(a0, a1) != 0) return &a0[a1];
    return 0;
}

}
