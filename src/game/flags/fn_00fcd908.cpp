#include "wkc2.h"

extern "C" {


struct unk_00fcd908_a0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
};
void fn_00fcd908(unk_00fcd908_a0* a0) {
    int v1;
    int v2;
    if ((int)(a0->f_8) > (int)(-1)) {
        v2 = (int)(0);
        do {
            FIELD(u32, (int)((u32)(v2) << 2) + (int)(a0->f_0), 0) = (u32)(-1);
            v1 = (int)(a0->f_8 + 1);
            v2 = (int)(v2 + 1);
        } while ((int)(v1) > (int)(v2));
    }
    a0->f_4 = (u32)(0);
}

}
