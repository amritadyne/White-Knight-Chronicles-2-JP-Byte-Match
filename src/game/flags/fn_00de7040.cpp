#include "wkc2.h"

extern "C" {

void fn_00c91590(void*, void*, void*);

struct unk_00de7040_a0 {
    char pad_0[20];
    u32 f_14;
};
struct unk_00de7040_a1 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4(void*, u32, int);
};
extern char g_00de7040_0[];
extern char g_00de7040_1[];
void fn_00de7040(unk_00de7040_a0* a0, unk_00de7040_a1* a1) {
    a1->vf4((void*)(g_00de7040_0), (u32)(a0->f_14), (int)(0));
    fn_00c91590((void*)(a0), (void*)(a1), (void*)(g_00de7040_1));
}

}
