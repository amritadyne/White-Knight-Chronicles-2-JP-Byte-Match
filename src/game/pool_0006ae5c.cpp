#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
int fn_0002b8ec(bv_ret_s12, u32, int);
static int __attribute__((noinline)) stub_0006a1d0(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }

static inline int w_0002b8ecr(const bv_ret_s12& p0, void*& p1, int p2) { return fn_0002b8ec(p0, (u32)p1, p2); }
struct unk_0006ae5c_a0 {
    char pad_0[24];
    u32 f_18;
};
int fn_0006ae5c(unk_0006ae5c_a0* a0) {
    int t2;
    stub_0006a1d0();
    if ((int)(a0->f_18) != (int)(0)) {
        t2 = w_0002b8ecr(fn_0002b48c((int)(2)), *(void**)&a0->f_18, (int)(0));
    }
    return (int)(0);
}

}
