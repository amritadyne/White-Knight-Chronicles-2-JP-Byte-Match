#include "wkc2.h"

extern "C" {


struct unk_00f3f23c_a0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual int vf6(void);
    char pad_4[8];
    u8 f_c;
    char pad_d[7];
    float f_14;
};
void fn_00f3f23c(unk_00f3f23c_a0* a0, float f0) {
    int t0;
    if ((int)((u32)(a0->f_c) & 0x1) == (int)(0)) {
        a0->f_14 = a0->f_14 + f0;
        t0 = a0->vf6();
    }
}

}
