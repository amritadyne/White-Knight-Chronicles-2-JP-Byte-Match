#include "wkc2.h"

extern "C" {


struct unk_00f47c58_a0_1c;
struct unk_00f47c58_a0_1c {
    char pad_0[32];
    u8 f_20;
};
struct unk_00f47c58_a0 {
    char pad_0[28];
    unk_00f47c58_a0_1c* f_1c;
    char pad_20[12];
    u32 f_2c;
    char pad_30[156];
    u8 f_cc;
    u8 f_cd;
    u8 f_ce;
    char pad_cf[1];
    float f_d0;
};
struct unk_00f47c58_a2 {
    char pad_0[12];
    u8 f_c;
    u8 f_d;
    u8 f_e;
    u8 f_f;
    float f_10;
};
struct unk_00f47c58_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4(int, void*, void*);
};
void fn_00f47c58(unk_00f47c58_a0* a0, int a1, unk_00f47c58_a2* a2) {
    a2->f_c = (u8)(a0->f_1c->f_20);
    a2->f_d = (u8)(a0->f_cc);
    a2->f_e = (u8)(a0->f_cd);
    a2->f_f = (u8)(a0->f_ce);
    a2->f_10 = a0->f_d0;
    ((unk_00f47c58_vc0*)(a0->f_2c))->vf4((int)(a1), (void*)(a0), (void*)(a2));
    a0->f_cc = (u8)(a2->f_d);
    a0->f_cd = (u8)(a2->f_e);
    a0->f_ce = (u8)(a2->f_f);
    a0->f_d0 = a2->f_10;
}

}
