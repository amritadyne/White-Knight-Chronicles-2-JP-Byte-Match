#include "wkc2.h"

extern "C" {


struct unk_00b8fccc_a0 {
    void* f_0;
    u8 f_4;
};
void* fn_00b8fccc(u32* a0, u32 a1, void* a2) {
    u32 v = a1;
    if (a2 != 0) {
        *a0++ = (u32)a2;
        v = a1 | 1;
    }
    *a0++ = v;
    return a0;
}
}
