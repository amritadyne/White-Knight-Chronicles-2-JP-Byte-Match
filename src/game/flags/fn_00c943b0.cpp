#include "wkc2.h"

extern "C" {

int fn_00c86adc(u32);
int fn_00c9f170(void*, u32, int);
void fn_00c9f23c(void*, int, int);
void fn_00c9f8ac(void*);
void fn_00c9fc28(void*, int);

struct unk_00c943b0_a0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
};
void fn_00c943b0(unk_00c943b0_a0* a0, int a1) {
    int t1;
    int t2;
    int t3;
    char l[8] __attribute__((aligned(8)));
    u32 v0;
    u32 v1;
    int v15;
    u32 v16;
    void* v17;
    u32 v20;
    fn_00c9f23c((void*)((&l)), (int)(a1), (int)(1));
    v0 = (u32)(a0->f_0);
    t1 = fn_00c86adc((u32)(v0));
    t2 = fn_00c9f170((void*)((&l)), (u32)(v0), (int)(t1));
    if ((int)(a0->f_8) > (int)(0)) {
        v1 = (u32)(a0->f_8);
        v15 = (int)(0);
        do {
            v16 = (u32)(FIELD(u32, (int)((u32)(v15) << 3) + (int)(a0->f_4), 4));
            v17 = (void*)((int)((u32)(v15) << 3) + (int)(a0->f_4));
            t3 = fn_00c86adc((u32)(v16));
            fn_00c9f170((void*)((&l)), (u32)(v16), (int)(t3));
            fn_00c9fc28((void*)((&l)), (int)((int)FIELD(u32, v17, 0)));
            v15 = (int)(v15 + 1);
        } while ((int)(v1) != (int)(v15));
        v20 = (u32)(v1);
    } else {
        v20 = (u32)(a0->f_8);
    }
    fn_00c9fc28((void*)((&l)), (int)((int)v20));
    fn_00c9f8ac((void*)((&l)));
}

}
