#include "wkc2.h"

extern "C" {


struct unk_00d8d230_a0 {
    char pad_0[24];
    u32 f_18;
    char pad_1c[4];
    vec f_20;
};
struct unk_00d8d230_a1 {
    vec f_0;
};
struct unk_00d8d230_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7();
    virtual void vf8();
    virtual void vf9();
    virtual void vf10();
    virtual void vf11();
    virtual void vf12();
    virtual void vf13();
    virtual void vf14();
    virtual void vf15();
    virtual void vf16();
    virtual void vf17();
    virtual void vf18(void);
};
void fn_00d8d230(unk_00d8d230_a0* a0, unk_00d8d230_a1* a1) {
    ((unk_00d8d230_vc0*)(a0->f_18))->vf18();
    a1->f_0 = vec_add(a1->f_0, a0->f_20);
}

}
