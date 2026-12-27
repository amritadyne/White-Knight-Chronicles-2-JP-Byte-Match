#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
int fn_0002b8ec(bv_ret_s12, u32, int);

static inline int w_0002b8ecr(const bv_ret_s12& p0, void*& p1, int p2) { return fn_0002b8ec(p0, (u32)p1, p2); }
struct unk_0001a870_a0 {
    char pad_0[25612];
    u32 f_640c;
    char pad_6410[16];
    u32 f_6420;
};
void fn_0001a870(unk_0001a870_a0* a0) {
    int t1;
    char l[24] __attribute__((aligned(8)));
    a0->f_6420 = (u32)(0);
    if ((int)(a0->f_640c) != (int)(0)) {
        t1 = w_0002b8ecr(fn_0002b48c((int)(6)), *(void**)&a0->f_640c, (int)(0));
        a0->f_640c = (u32)(0);
    } else {
    }
    return;
}

}
