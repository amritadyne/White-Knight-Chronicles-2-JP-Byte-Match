#include "wkc2.h"

extern "C" {


struct unk_0055e57c_a0 {
    char pad_0[8];
    u32 f_8;
};
struct unk_0055e57c_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void* vf2(void*);
};
void* fn_0055e57c(unk_0055e57c_a0* a0, void* a1) {
    void* t0;
    int v0;
    int v1;
    if ((int)(a0->f_8) != (int)(0)) {
        t0 = ((unk_0055e57c_vc0*)(a0->f_8))->vf2((void*)(a1));
        if ((int)(t0) != (int)(0)) {
            v0 = (int)(FIELD(u32, t0, 4));
        } else {
            v0 = (int)(0);
        }
        v1 = (int)(v0);
    } else {
        v1 = (int)(0);
    }
    return (void*)(v1);
}

}
