#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00909dd8(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00909e2c_a1 {
    u8 f_0;
};
int fn_00909e2c(int a0, unk_00909e2c_a1* a1) {
    int t0;
    t0 = stub_00909dd8((int)(a0));
    a1->f_0 = (u8)(t0);
    return (int)(1);
}

}
