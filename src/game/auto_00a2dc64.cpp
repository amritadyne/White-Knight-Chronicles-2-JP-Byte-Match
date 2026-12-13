#include "wkc2.h"

extern "C" {


struct unk_00a2e57c_a0 {
    u32 f_0;
};
u32 fn_00a2e57c(unk_00a2e57c_a0* a0, void* a1) {
    if (a0 == 0) return 3;
    a0->f_0 = 0;
    if (a1 == 0) return 3;
    for (int i = 0; i < 256; i++) {
        if (((u32*)a1)[i] != 0) {
            if (FIELD(u32, ((u32*)a1)[i], 32) != 0) a0->f_0++;
        }
    }
    return 0;
}

}
