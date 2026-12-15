#include "wkc2.h"

extern "C" {


struct unk_003ca50c_a0 {
    char pad_0[4];
    u32 f_4;
};
void* fn_003ca50c(unk_003ca50c_a0* a0, int a1) {
    int v0;
    int v2;
    u32 v4;
    v2 = (int)(a0->f_4 + 9156);
    v4 = (u32)(a0->f_4);
    for (v0 = 0; v0 < 18; v0++) {
        if ((int)(FIELD(u8, v4, 9156)) == (int)(a1)) {
            return (void*)(v2);
        }
        v2 = (int)((char*)v2 + 2);
        v4 = (u32)((char*)v4 + 2);
    }
    return (void*)(0);
}

}
