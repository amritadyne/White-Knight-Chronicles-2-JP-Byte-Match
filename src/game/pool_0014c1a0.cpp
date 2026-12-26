#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
int fn_0002b8ec(bv_ret_s12, void*, int);

struct unk_0014c1a0_a0 {
    u32 f_0;
    u32 f_4;
};
void fn_0014c1a0(unk_0014c1a0_a0* a0) {
    int t0;
    int t1;
    bv_ret_s12 k12 = fn_0002b48c((int)((int)a0->f_0));
    if ((int)(a0->f_4) != (int)(0)) {
        t1 = fn_0002b8ec(k12, (void*)(a0->f_4), (int)(1310720));
        a0->f_4 = (u32)(0);
    }
}

}
