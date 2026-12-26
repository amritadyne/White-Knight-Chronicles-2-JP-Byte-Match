#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
void* fn_0002b9a0(bv_ret_s12, u32, int);

static inline void* w_0002b9a0(const bv_ret_s12& p0, u32 p1, int p2) { return fn_0002b9a0(p0, p1, p2); }
void* fn_004e068c(void* a0) {
    void* t1;
    t1 = w_0002b9a0(fn_0002b48c((int)(22)), (u32)(a0), (int)(0));
    return (void*)(t1);
}

}
