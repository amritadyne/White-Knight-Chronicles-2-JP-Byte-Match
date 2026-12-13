#include "wkc2.h"

extern "C" {


struct unk_00c5e9d8_a0 {
    char pad_0[64];
    u32 f_40;
};
struct unk_00c5e9d8_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual long long vf4(void);
};
long long fn_00c5e9d8(unk_00c5e9d8_a0* a0) {
    long long t0;
    long long v1;
    if ((int)(a0->f_40) != (int)(0)) {
        t0 = ((unk_00c5e9d8_vc0*)(a0->f_40))->vf4();
        v1 = (t0);
    } else {
        v1 = (int)(0);
    }
    return (v1);
}

}
