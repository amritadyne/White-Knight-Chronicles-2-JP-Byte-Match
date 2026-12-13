#include "wkc2.h"

extern "C" {


struct unk_003c9b90_a0 {
    char pad_0[164];
    u8 f_a4;
    u8 f_a5;
    u8 f_a6;
};
u32 fn_003c9b90(unk_003c9b90_a0* a0) {
    u32 n = 0;
    if (a0->f_a4) n++;
    if (a0->f_a5) n++;
    if (a0->f_a6) n++;
    return n;
}

}
