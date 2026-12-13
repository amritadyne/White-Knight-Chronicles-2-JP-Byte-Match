#include "wkc2.h"

extern "C" {

void* fn_01056a54(void*, void*, int);

struct unk_00d12864_l;
struct unk_00d12864_l {
    char pad_0[24];
    u32 f_18;
};
struct unk_00d12864_a0 {
    char pad_0[4];
    u8 f_4;
};
struct unk_00d12864_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7();
    virtual int vf8(void);
};
struct unk_00d12864_vc1 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual int vf7(void);
};
void* fn_00d12864(unk_00d12864_a0* a0, void* a1, void* a2) {
    void* t0;
    int t1;
    int t2;
    unk_00d12864_l l;
    int v2;
    if ((int)(a2) != (int)(0)) {
        FIELD(u32, a2, 0) = (u32)(0);
    }
    t0 = fn_01056a54((void*)((&a0->f_4)), (void*)(a1), (int)(0));
    if ((int)(t0) != (int)(0)) {
        if ((int)(a2) != (int)(0)) {
            t1 = ((unk_00d12864_vc0*)(t0))->vf8();
            FIELD(u32, a2, 0) = (u32)(t1);
        }
        t2 = ((unk_00d12864_vc1*)(t0))->vf7();
        v2 = (int)(t2);
    } else {
        v2 = (int)(0);
    }
    return (void*)(v2);
}

}
