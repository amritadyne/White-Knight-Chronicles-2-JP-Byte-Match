#include "wkc2.h"

extern "C" {


struct unk_008ee6c4_a0 {
    char pad_0[476];
    u32 f_1dc;
};
int fn_008ee6c4(unk_008ee6c4_a0* a0) {
    if ((int)(a0->f_1dc) != (int)(0)) {
        if ((int)(a0->f_1dc) != (int)(3)) {
            return (int)(0);
        }
    }
    return (int)(1);
}

}
