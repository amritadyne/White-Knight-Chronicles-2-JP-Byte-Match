#include "wkc2.h"

extern "C" {


struct unk_0045c824_a0 {
    char pad_0[8];
    u32 f_8;
    u32 f_c;
};
struct rec6_45c824 { char d[6]; };
void* fn_0045c824(unk_0045c824_a0* a0, u16 a1) {
    if (a0->f_8 == 0) return 0;
    if (a0->f_8 <= a1) return 0;
    return &((rec6_45c824*)a0->f_c)[a1];
}
}
