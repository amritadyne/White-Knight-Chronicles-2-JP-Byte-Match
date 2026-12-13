#include "wkc2.h"

extern "C" {


struct unk_003e4454_a0 {
    char pad_0[4];
    u32 f_4;
    char pad_8[2];
    u16 f_a;
    u16 f_c;
};
void* fn_003e4454(unk_003e4454_a0* a0, unsigned short a1) {
    char* r = 0;
    if (a1 < a0->f_a) r = (char*)a0->f_4 + a0->f_c * a1;
    return r;
}

}
