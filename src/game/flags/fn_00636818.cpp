#include "wkc2.h"

extern "C" {

int fn_00048e64(void*, u16, int);
void fn_0004e14c(void*, void*, void*, int, void*, void*);

struct unk_00636818_a0 {
    char pad_0[44];
    u16 f_2c;
    u16 f_2e;
    char pad_30[2];
    u16 f_32;
    char pad_34[146];
    u16 f_c6;
};
struct unk_00636818_a1 {
    char pad_0[404];
    u32 f_194;
};
void fn_00636818(unk_00636818_a0* a0, unk_00636818_a1* a1) {
    int t0;
    u32 v0;
    int v1;
    v0 = (u32)(a1->f_194);
    v1 = (int)((int)(short)(a0->f_32));
    t0 = fn_00048e64((void*)(a1), (u16)(a0->f_c6), (int)(800));
    fn_0004e14c((void*)(a1), (void*)(v0), (void*)((int)(t0) + (int)(v1)), (int)(0), (void*)((&a0->f_2c)), (void*)((&a0->f_2e)));
    a0->f_2c = (u16)(a0->f_2c + -38);
    a0->f_2e = (u16)(a0->f_2e + -26);
}

}
