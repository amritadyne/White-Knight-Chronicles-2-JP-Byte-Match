#include "wkc2.h"

extern "C" {

struct bv_ret_s12 { u32 f_0; u32 f_4; u32 f_8; };
bv_ret_s12 fn_0002b48c(int);
void* fn_0002b9a0(bv_ret_s12, void*, int);
int fn_00bc2f30(void*, int, void*);

void* fn_0001b06c(void* a0) {
    void* t1;
    int t2;
    bv_ret_s12 k12 = fn_0002b48c((int)(6));
    t1 = fn_0002b9a0(k12, (void*)(a0), (int)(0));
    if ((int)(t1) != (int)(0)) {
        t2 = fn_00bc2f30((void*)(t1), (int)(0), (void*)(a0));
    }
    return (void*)(t1);
}

}
