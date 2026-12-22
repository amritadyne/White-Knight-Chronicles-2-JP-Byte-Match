#include "wkc2.h"

extern "C" {


struct unk_00dcc4fc_a0 {
    virtual void vf0();
    virtual void vf1(void);
    char pad_4[8];
    u32 f_c;
    u32 f_10;
};
struct unk_00dcc4fc_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7();
    virtual void vf8(void);
};
struct unk_00dcc4fc_vc1 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7();
    virtual int vf8(long long);
};
void fn_00dcc4fc(unk_00dcc4fc_a0* a0, long long a1) {
    int t1;
    ((unk_00dcc4fc_vc0*)(a0->f_c))->vf8();
    if ((int)(a0->f_10) != (int)(0)) {
        t1 = ((unk_00dcc4fc_vc1*)(a0->f_10))->vf8(a1);
        a0->f_10 = (u32)(0);
    }
    a0->vf1();
}

}
