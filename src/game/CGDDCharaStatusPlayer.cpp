#include "wkc2.h"

extern "C" {


struct unk_0038abbc_a0 {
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
    virtual void* vf17(int);
};
u64 fn_0038abbc(unk_0038abbc_a0* a0) {
    void* t0;
    u32 v0;
    t0 = a0->vf17((int)(0));
    if ((int)(t0) != (int)(0)) {
        v0 = FIELD(u32, t0, 12);
    } else {
        v0 = (int)(0);
    }
    return v0;
}

}
