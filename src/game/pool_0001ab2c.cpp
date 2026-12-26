#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
void fn_0002b8ec(bv_ret_s12, void*, int);

void fn_0001ab2c(void* a0) {
    bv_ret_s12 k12 = fn_0002b48c((int)(6));
    fn_0002b8ec(k12, (void*)(a0), (int)(0));
}

}
