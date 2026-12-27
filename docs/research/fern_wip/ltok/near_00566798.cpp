// flags -O2
#include "wkc2.h"

extern "C" {

void fn_0059b038(u32, void*);
int fn_00bc2f30(void*, int, int);

struct unk_00566798_g1694;
struct unk_00566798_g1694 {
    char pad_0[24];
    u8 f_18;
    char pad_19[767];
    u32 f_318;
};
struct unk_00566798_a0 {
    char pad_0[8];
    u32 f_8;
};
struct unk_00566798_a1 {
    u32 f_0;
};
extern unk_00566798_g1694 g_00566798_0;
int fn_00566798(unk_00566798_a0* a0, unk_00566798_a1* a1, int a2) {
    int v1;
    fn_00bc2f30((void*)((&(&g_00566798_0)->f_18)), (int)(0), (int)(772));
    fn_0059b038((u32)(a0->f_8), (void*)((&(&g_00566798_0)->f_18)));
    if ((u32)((&g_00566798_0)->f_318) > (u32)(a2)) {
        a1->f_0 = (u32)(FIELD(u32, (char*)(&g_00566798_0) + (int)((int)((u32)(a2) << 2)), 24));
        v1 = (int)(1);
    } else {
        v1 = (int)(0);
    }
    return (int)(v1);
}

}
