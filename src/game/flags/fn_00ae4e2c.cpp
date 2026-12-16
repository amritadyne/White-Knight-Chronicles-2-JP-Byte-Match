#include "wkc2.h"

extern "C" {


struct unk_00ae4e2c_a0 {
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
    virtual void vf16(void*, int);
};
void fn_00ae4e2c(unk_00ae4e2c_a0* a0, int a1) {
    char l[8] __attribute__((aligned(8)));
    int v6;
    if ((int)(a1) != (int)(0)) {
        v6 = (int)(0);
        do {
            a0->vf16((void*)((&l)), (int)(4));
            v6 = (int)(v6 + 1);
        } while ((int)(a1) != (int)(v6));
    }
}

}
