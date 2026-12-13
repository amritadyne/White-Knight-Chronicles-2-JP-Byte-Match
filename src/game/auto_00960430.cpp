#include "wkc2.h"

extern "C" {


struct unk_00961828_a0 {
    char pad_0[72];
    u32 f_48;
    char pad_4c[8];
    u32 f_54;
};
int fn_00961828(unk_00961828_a0* a0, int a1) {
    if (a1 != 0) {
        int v2 = (int)(a0->f_48 + 116);
        for (u32 v0 = 0; v0 < a0->f_54; v0++) {
            if (FIELD(u32, v2, 0) != 0) {
                if (FIELD(u32, v2, 0) == (u32)a1) return 0;
            }
            v2 = (int)((char*)v2 + 336);
        }
        return 1;
    }
    return 0;
}

}
