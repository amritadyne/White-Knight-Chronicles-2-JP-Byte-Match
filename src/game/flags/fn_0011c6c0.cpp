#include "wkc2.h"

extern "C" {


void fn_0011c6c0(int a0, int a1) {
    if ((u32)(a1) > (u32)(15)) {
        return;
    }
    FIELD(u16, ((int)(a0) + 786432) + -12276, 0) = (u16)((u32)((u32)(1) << (int)((u32)(a1) & 0xf)) | (u32)(FIELD(u16, ((int)(a0) + 786432) + -12276, 0)));
}

}
