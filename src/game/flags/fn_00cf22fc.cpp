#include "wkc2.h"

extern "C" {

void fn_00cb92e4(void*, int, int);

struct unk_00cf22fc_a0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6(u32, void*);
    char pad_4[36];
    u8 f_28;
    char pad_29[11];
    u32 f_34;
};
void fn_00cf22fc(unk_00cf22fc_a0* a0, int a1, int a2) {
    a0->f_34 = (u32)(a1);
    fn_00cb92e4((void*)((&a0->f_28)), (int)(a1), (int)(a2));
    a0->vf6((u32)(a0->f_34), (void*)((&a0->f_34)));
}

}
