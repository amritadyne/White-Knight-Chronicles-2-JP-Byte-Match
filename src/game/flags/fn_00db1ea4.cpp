#include "wkc2.h"

extern "C" {

void fn_00e7cf50(void*, void*);

struct unk_00db1ea4_l;
struct unk_00db1ea4_l {
    u32 f_0;
    void* f_4;
    char pad_8[4];
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
};
struct unk_00db1ea4_a0 {
    char pad_0[8];
    u32 f_8;
    char pad_c[4];
    u8 f_10;
};
struct unk_00db1ea4_a2 {
    u32 f_0;
};
struct unk_00db1ea4_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual int vf5(void);
};
void fn_00db1ea4(unk_00db1ea4_a0* a0, int a1, unk_00db1ea4_a2* a2, int a3, int a4) {
    int t0;
    unk_00db1ea4_l l;
    l.f_0 = (u32)(a1);
    l.f_10 = (u32)(a3);
    l.f_18 = (u32)(a4);
    l.f_4 = (void*)(a2);
    l.f_14 = (u32)(a0->f_8);
    t0 = ((unk_00db1ea4_vc0*)(FIELD(u32, a2, 0)))->vf5();
    l.f_c = (u32)(t0);
    fn_00e7cf50((void*)((&a0->f_10)), (void*)((&l)));
}

}
