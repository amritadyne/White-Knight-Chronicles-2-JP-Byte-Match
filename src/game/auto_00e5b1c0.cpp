#include "wkc2.h"

extern "C" {

void fn_00c8945c(void*, void*);

struct unk_00e5b7cc_a0 {
    char pad_0[32];
    u8 f_20;
    char pad_21[47];
    u8 f_50;
};
void fn_00e5b7cc(unk_00e5b7cc_a0* a0, void* a1, void* a2) {
    fn_00c8945c((void*)((&a0->f_20)), a1);
    fn_00c8945c((void*)((&a0->f_50)), a2);
}

}
