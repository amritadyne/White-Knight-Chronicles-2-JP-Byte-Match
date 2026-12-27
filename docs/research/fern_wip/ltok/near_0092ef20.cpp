// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_00bc8150(void*, u32, u32);
void fn_00bc97e0(void*, u32, int, void*, void*, void*, void*, float);

struct unk_0092ef20_a0_24;
struct unk_0092ef20_a0_24 {
    char pad_0[5372];
    u32 f_14fc;
};
struct unk_0092ef20_a0 {
    char pad_0[36];
    unk_0092ef20_a0_24* f_24;
    char pad_28[140];
    u32 f_b4;
    char pad_b8[2];
    u8 f_ba;
    char pad_bb[1];
    u8 f_bc;
    char pad_bd[3];
    u8 f_c0;
    char pad_c1[3];
    u8 f_c4;
};
struct unk_0092ef20_a2 {
    char pad_0[404];
    u32 f_194;
};
int fn_0092ef20(unk_0092ef20_a0* a0, float f0, unk_0092ef20_a2* a2) {
    int t1;
    u32 v0;
    v0 = (u32)(a2->f_194);
    a0->f_24->f_14fc = (u32)(3);
    fn_00bc97e0((void*)(a2), (u32)(v0), (int)(11), (void*)((&a0->f_c0)), (void*)((&a0->f_ba)), (void*)((&a0->f_bc)), (void*)(a0->f_24), (float)(f0 * 30.0f));
    if ((int)(a0->f_c4) == (int)(0)) {
        return (int)(3);
    }
    t1 = fn_00bc8150((void*)(a2), (u32)(v0), (u32)(a0->f_b4));
    if ((int)((u32)(t1) & 0xff) != (int)(0)) {
        return (int)(3);
    }
    a0->f_c4 = (u8)((u32)(t1) & 0xff);
    return (int)(4);
}

}
