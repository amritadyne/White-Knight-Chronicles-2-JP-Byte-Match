#include "wkc2.h"

extern "C" {

int fn_00c931ac(void*, u32);
void* fn_00cb88d8(void*, void*, int);
int fn_00cda30c(u32, int, u32, u32);

struct unk_00cdb060_l;
struct unk_00cdb060_l {
    u8 f_0;
};
struct unk_00cdb060_a0 {
    char pad_0[4];
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
};
struct unk_00cdb060_a1 {
    char pad_0[4];
    u32 f_4;
};
struct unk_00cdb060_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void* vf5(void*);
};
void fn_00cdb060(unk_00cdb060_a0* a0, unk_00cdb060_a1* a1) {
    int t1;
    void* t2;
    void* t3;
    int t4;
    unk_00cdb060_l l;
    u32 v0;
    v0 = (u32)(FIELD(u32, FIELD(u32, a1, 0), 0));
    fn_00cda30c((u32)(a1->f_4), (int)((int)a0->f_c), (u32)(a0->f_10), (u32)(a0->f_14));
    t1 = fn_00c931ac((void*)((&l)), (u32)(a1->f_4));
    if ((int)(l.f_0) != (int)(0)) {
        t2 = fn_00cb88d8((void*)(a0->f_4 + 40), (void*)(v0), (int)(0));
        t3 = ((unk_00cdb060_vc0*)(a0->f_8))->vf5((void*)(t2));
        a1->f_4 = (u32)(t3);
        t4 = fn_00cda30c((u32)(t3), (int)((int)a0->f_c), (u32)(a0->f_10), (u32)(a0->f_14));
    }
}

}
