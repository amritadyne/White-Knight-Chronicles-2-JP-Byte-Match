#include "wkc2.h"

extern "C" {


struct unk_00cd9094_l;
struct unk_00cd9094_l {
    char pad_0[48];
    vec f_30;
};
struct unk_00cd9094_a0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4(void*);
};
struct unk_00cd9094_a1 {
    vec f_0;
};
void fn_00cd9094(unk_00cd9094_a0* a0, unk_00cd9094_a1* a1) {
    unk_00cd9094_l l;
    a0->vf4((void*)((&l)));
    a1->f_0 = l.f_30;
}

}
