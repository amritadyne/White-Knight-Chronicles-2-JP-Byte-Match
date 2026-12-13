#include "wkc2.h"

extern "C" {


struct unk_0096aa7c_a0 {
    u32 f_0;
    u32 f_4;
};
int fn_0096aa7c(unk_0096aa7c_a0* a0, int a1) {
    if (a1 == 0) return 0;
    u32* p = (u32*)(a0->f_0 + 20);
    for (int i = 0; i < (int)a0->f_4; i++) {
        if (*p != 0 && *p == (u32)a1) return 0;
        p = (u32*)((char*)p + 112);
    }
    return 1;
}

}
