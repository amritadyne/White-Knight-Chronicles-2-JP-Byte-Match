#include "wkc2.h"

extern "C" {


void fn_00ae0928(int a0, int a1, int a2) {
    int v1;
    if ((int)(a2) == (int)(0)) {
        return;
    }
    v1 = (int)(0);
    do {
        FIELD(u32, (int)(v1) + (int)(a0), 0) = (u32)((u32)((u32)(FIELD(u8, (int)(a1) + (int)(v1), 0)) | (u32)((u32)(FIELD(u8, (int)(a1) + (int)(v1), 1)) << 8)) | (u32)((u32)((u32)(FIELD(u8, (int)(a1) + (int)(v1), 2)) << 16) | (u32)((u32)(FIELD(u8, (int)(a1) + (int)(v1), 3)) << 24)));
        v1 = (int)(v1 + 4);
    } while ((u32)(a2) > (u32)(v1));
}

}
