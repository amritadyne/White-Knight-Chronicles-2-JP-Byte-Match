#include "wkc2.h"

extern "C" {

void fn_00c8e19c(void*, void*, int);

struct unk_00e564c0_a0 {
    char pad_0[32];
    u8 f_20;
    char pad_21[15];
    u8 f_30;
};
void fn_00e564c0(unk_00e564c0_a0* a0, void* a1, void* a2, int a3) {
    fn_00c8e19c((void*)((&a0->f_20)), a1, (int)(a3));
    fn_00c8e19c((void*)((&a0->f_30)), a2, (int)(a3));
}

}
