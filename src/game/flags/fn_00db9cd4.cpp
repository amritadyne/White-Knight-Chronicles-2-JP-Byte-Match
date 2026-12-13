#include "wkc2.h"

extern "C" {


struct unk_00db9cd4_a0 {
    virtual void vf0();
    virtual void vf1(void);
    char pad_4[4];
    u32 f_8;
    u16 f_c;
};
struct unk_00db9cd4_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual int vf6(u16, void*);
};
void fn_00db9cd4(unk_00db9cd4_a0* a0, void* a1) {
    int t0;
    if ((int)(a0->f_c) != (int)(65535)) {
        t0 = ((unk_00db9cd4_vc0*)(a0->f_8))->vf6((u16)((u16)a0->f_c), (void*)(a1));
    }
    a0->vf1();
}

}
