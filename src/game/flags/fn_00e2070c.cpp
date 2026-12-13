#include "wkc2.h"

extern "C" {

void fn_00c922e8(void*);
void fn_00e059e8(u32, void*);
void fn_00e05c40(u32, void*);

struct unk_00e2070c_a0 {
    char pad_0[8];
    u8 f_8;
    char pad_9[7];
    u8 f_10;
    char pad_11[3];
    u32 f_14;
};
void fn_00e2070c(unk_00e2070c_a0* a0) {
    fn_00e05c40((u32)(a0->f_14), (void*)((&a0->f_8)));
    fn_00e059e8((u32)(a0->f_14), (void*)((&a0->f_10)));
    fn_00c922e8((void*)(a0));
}

}
