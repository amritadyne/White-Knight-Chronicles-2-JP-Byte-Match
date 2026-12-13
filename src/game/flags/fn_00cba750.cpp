#include "wkc2.h"

extern "C" {


struct unk_00cba750_a5 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6(int, void*, void*, int, int);
};
struct unk_00cba750_vc0 {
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
    virtual int vf17(int);
};
extern char g_00cba750_0[];
void fn_00cba750(void* a0, void* a1, int a2, int a3, int a4, unk_00cba750_a5* a5) {
    int t0;
    t0 = ((unk_00cba750_vc0*)(FIELD(u32, g_00cba750_0, 0)))->vf17((int)((int)(a3) * (int)(a4)));
    a5->vf6((int)(3), (void*)(a0), (void*)(a1), (int)((int)(a4) * (int)(a2)), (int)(t0));
}

}
