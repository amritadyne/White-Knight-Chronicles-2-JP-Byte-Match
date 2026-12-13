#include "wkc2.h"

extern "C" {


struct unk_0059a1a4_a0_0;
struct unk_0059a1a4_a0_0 {
    u8 f_0;
    char pad_1[19];
    u8 f_14;
};
struct unk_0059a1a4_a0 {
    unk_0059a1a4_a0_0* f_0;
};
void fn_0059a1a4(unk_0059a1a4_a0* a0, u8 a1) {
    if (a0->f_0->f_0 == 0) a0->f_0->f_14 += a1;
}

}
