#include "wkc2.h"

extern "C" {

void fn_00f54ba4(void*, void*);

struct unk_00f54748_a1_1c;
struct unk_00f54748_a1_1c {
    char pad_0[32];
    u8 f_20;
};
struct unk_00f54748_a0 {
    char pad_0[20];
    u16 f_14;
};
struct unk_00f54748_a1 {
    char pad_0[28];
    unk_00f54748_a1_1c* f_1c;
};
void fn_00f54748(unk_00f54748_a0* a0, unk_00f54748_a1* a1) {
    fn_00f54ba4((void*)(a0), (void*)(a1));
    a0->f_14 = (u16)((int)(a0->f_14) - (int)(a1->f_1c->f_20));
}

}
