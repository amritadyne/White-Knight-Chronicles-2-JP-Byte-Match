#include "wkc2.h"

extern "C" {

void fn_00c91590(void*, void*, void*);

struct unk_00d88dc4_a0 {
    char pad_0[20];
    u32 f_14;
    char pad_18[28];
    u32 f_34;
};
struct unk_00d88dc4_a1 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4(void*, u32, int);
};
extern char g_00d88dc4_0[];
extern char g_00d88dc4_1[];
extern char g_00d88dc4_2[];
void fn_00d88dc4(unk_00d88dc4_a0* a0, unk_00d88dc4_a1* a1) {
    a1->vf4((void*)(g_00d88dc4_0), (u32)(a0->f_34), (int)(0));
    a1->vf4((void*)(g_00d88dc4_1), (u32)(a0->f_14), (int)(0));
    fn_00c91590((void*)(a0), (void*)(a1), (void*)(g_00d88dc4_2));
}

}
