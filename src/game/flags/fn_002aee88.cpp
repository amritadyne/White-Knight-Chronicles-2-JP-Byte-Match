#include "wkc2.h"

extern "C" {


struct unk_002aee88_a0 {
    char pad_0[96];
    u32 f_60;
};
void fn_002aee88(unk_002aee88_a0* a0, int a1) {
    int v0;
    void* v2;
    v2 = (void*)(a0);
    for (v0 = 0; v0 < 8; v0++) {
        FIELD(u32, v2, 4) = (u32)(0);
        FIELD(u32, v2, 0) = (u32)(0);
        v2 = (void*)((char*)v2 + 12);
    }
    a0->f_60 = (u32)(a1);
}

}
