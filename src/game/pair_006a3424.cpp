#include "wkc2.h"

extern "C" {

int fn_00048e64(void*, int, u16);
int fn_0004dfc8(void*, u32, void*, int, u8);

struct unk_006a3424_a0 {
    char pad_0[308];
    u16 f_134;
};
struct unk_006a3424_a1 {
    char pad_0[404];
    u32 f_194;
};
void fn_006a3424(unk_006a3424_a0* a0, unk_006a3424_a1* a1, bool a2, u8 a3) {
    int t2;
    int t0;
    int t5;
    int t4;
    u32 v0;
    int v1;
    if ((int)(a1) != (int)(0)) {
        v0 = (u32)(a1->f_194);
        t0 = fn_00048e64((void*)(a1), (int)(53), (u16)(a0->f_134));
        fn_0004dfc8((void*)(a1), (u32)(v0), (void*)((int)(t0) + (int)((u32)(a2) & 0xff)), (int)(1), (u8)((u8)((u32)(a3) ^ 0x1)));
        t2 = fn_00048e64((void*)(a1), (int)(51), (u16)(a0->f_134));
        v1 = (int)(t5);
        fn_0004dfc8((void*)(a1), (u32)(v0), (void*)((int)((u32)(a2) & 0xff) + (int)(t2)), (int)(1), (u8)((u8)a3)); __typeof__(fn_00048e64((void*)(a1), (int)(52), (u16)(a0->f_134))) x_0 = fn_00048e64((void*)(a1), (int)(52), (u16)(a0->f_134));
        t4 = x_0;
        t5 = fn_0004dfc8((void*)(a1), (u32)(v0), (void*)((int)((u32)(a2) & 0xff) + (int)(t4)), (int)(1), (u8)((u8)a3));} else {
        v1 = (u32)(a1);
    }
    return;
}

}
