#include "wkc2.h"

extern "C" {

void* fn_00de3f44(u32);

struct unk_00de2a30_a0 {
    char pad_0[24];
    u32 f_18;
};
struct unk_00de2a30_vc0 {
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
    virtual void vf10(void*, void*, void*);
};
void fn_00de2a30(unk_00de2a30_a0* a0, void* a1, void* a2, void* a3) {
    void* t0;
    t0 = fn_00de3f44((u32)(a0->f_18));
    ((unk_00de2a30_vc0*)(t0))->vf10((void*)(a1), (void*)(a2), (void*)(a3));
}

}
