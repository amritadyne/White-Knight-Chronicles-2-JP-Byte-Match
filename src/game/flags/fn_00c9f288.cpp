#include "wkc2.h"

extern "C" {

void fn_00c91ca4(int);
void fn_00c922e8(u32);

struct unk_00c9f288_a0 {
    char pad_0[8];
    u32 f_8;
};
void fn_00c9f288(unk_00c9f288_a0* a0, int a1) {
    fn_00c91ca4((int)(a1));
    fn_00c922e8((u32)(a0->f_8));
    a0->f_8 = (u32)(a1);
}

}
