#include "wkc2.h"

extern "C" {

void fn_00c91590(void*, void*, void*);

struct unk_00d8d100_a0 {
    char pad_0[24];
    u32 f_18;
};
struct unk_00d8d100_a1 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4(void*, u32, int);
};
extern char g_00d8d100_0[];
extern char g_00d8d100_1[];
void fn_00d8d100(unk_00d8d100_a0* a0, unk_00d8d100_a1* a1) {
    a1->vf4((void*)(g_00d8d100_0), (u32)(a0->f_18), (int)(0));
    fn_00c91590((void*)(a0), (void*)(a1), (void*)(g_00d8d100_1));
}

}
