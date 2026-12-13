#include "wkc2.h"

extern "C" {


void fn_00ae08d8(int a0, int a1, int a2) {
    int v1;
    if ((int)(a2) == (int)(0)) {
        return;
    }
    v1 = (int)(0);
    do {
        FIELD(u8, (int)(v1) + (int)(a0), 0) = (u8)(FIELD(u32, (int)(v1) + (int)(a1), 0));
        FIELD(u8, (int)(v1) + (int)(a0), 1) = (u8)((u32)(FIELD(u32, (int)(v1) + (int)(a1), 0)) >> 8);
        FIELD(u8, (int)(v1) + (int)(a0), 2) = (u8)(FIELD(u16, (int)(v1) + (int)(a1), 0));
        FIELD(u8, (int)(v1) + (int)(a0), 3) = (u8)(FIELD(u8, (int)(v1) + (int)(a1), 0));
        v1 = (int)(v1 + 4);
    } while ((u32)(a2) > (u32)(v1));
}

}
