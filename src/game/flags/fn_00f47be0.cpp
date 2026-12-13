#include "wkc2.h"

extern "C" {


struct unk_00f47be0_a0 {
    char pad_0[32];
    u32 f_20;
    char pad_24[120];
    u32 f_9c;
    char pad_a0[16];
    u8 f_b0;
};
struct unk_00f47be0_a2 {
    char pad_0[13];
    u8 f_d;
};
struct unk_00f47be0_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4(int, void*, u32, void*);
};
void fn_00f47be0(unk_00f47be0_a0* a0, int a1, unk_00f47be0_a2* a2) {
    a2->f_d = (u8)(a0->f_b0);
    ((unk_00f47be0_vc0*)(a0->f_20))->vf4((int)(a1), (void*)(a0), (u32)(a0->f_9c), (void*)(a2));
    a0->f_b0 = (u8)(a2->f_d);
}

}
