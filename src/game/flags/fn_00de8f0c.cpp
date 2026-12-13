#include "wkc2.h"

extern "C" {

void fn_00eb4f38(void*, u32, int);

struct unk_00de8f0c_a0 {
    virtual void vf0();
    virtual void vf1(void);
    char pad_4[4];
    u32 f_8;
    char pad_c[36];
    u8 f_30;
};
void fn_00de8f0c(unk_00de8f0c_a0* a0, int a1) {
    fn_00eb4f38((void*)((&a0->f_30)), (u32)(a0->f_8), (int)(a1));
    a0->vf1();
}

}
