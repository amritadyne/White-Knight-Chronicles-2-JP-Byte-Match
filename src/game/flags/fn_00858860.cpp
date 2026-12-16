#include "wkc2.h"

extern "C" {


struct unk_00858860_a1 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual int vf4(void);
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
    virtual void vf18();
    virtual void vf19();
    virtual void vf20();
    virtual void vf21();
    virtual void vf22();
    virtual void vf23();
    virtual void vf24();
    virtual void vf25();
    virtual void vf26();
    virtual void vf27();
    virtual void vf28();
    virtual int vf29(void);
};
struct unk_00858860_a2 {
    char pad_0[6];
    u16 f_6;
};
int fn_00858860(int a0, unk_00858860_a1* a1, unk_00858860_a2* a2) {
    int t0;
    int t1;
    if (a2 != 0) {
        t0 = a1->vf4();
        if ((int)(FIELD(u32, a2, 0)) != (int)(t0)) {
            return (int)(0);
        }
        t1 = a1->vf29();
        if ((int)((int)(signed char)(t1)) >= (int)(a2->f_6)) {
            return (int)(1);
        }
        return (int)(0);
    }
    return (int)(0);
}

}
