#include "wkc2.h"

extern "C" {

void fn_00c8945c(void*, void*);

struct unk_00c8a2b8_a0 {
    vec f_0;
    u8 f_10;
};
struct unk_00c8a2b8_a1 {
    char pad_0[48];
    vec f_30;
};
void fn_00c8a2b8(unk_00c8a2b8_a0* a0, unk_00c8a2b8_a1* a1) {
    fn_00c8945c((void*)(a1), (void*)((&a0->f_10)));
    a1->f_30 = a0->f_0;
}

}
