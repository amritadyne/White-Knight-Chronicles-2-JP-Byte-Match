#include "wkc2.h"

extern "C" {

void fn_00cb6650(u32);

struct unk_00ca9b08_a0 {
    char pad_0[16];
    u32 f_10;
    u8 f_14;
    char pad_15[7];
    u32 f_1c;
};
void fn_00ca9b08(unk_00ca9b08_a0* a0) {
    u32 v0;
    int v11;
    if ((int)(a0->f_14) != (int)(0)) {
        if ((int)(a0->f_10) > (int)(0)) {
            v0 = (u32)(a0->f_10);
            v11 = (int)(0);
            do {
                fn_00cb6650((u32)(a0->f_1c));
                v0 = (u32)(a0->f_10);
                v11 = (int)(v11 + 1);
            } while ((int)(v0) > (int)(v11));
        }
        a0->f_14 = (u8)(0);
    }
}

}
