#include "wkc2.h"

extern "C" {

void fn_00bc8110(void*, u32, void*, int, int);
void fn_00bc8680(void*, u32, void*, float);
int fn_00bc8a00(void*, u32, void*, int, int);

struct unk_008341e0_a0 {
    char pad_0[768];
    u32 f_300;
};
struct unk_008341e0_a1 {
    char pad_0[404];
    u32 f_194;
};
void fn_008341e0(unk_008341e0_a0* a0, unk_008341e0_a1* a1, void* a2, u32 a3) {
    int t0;
    u32 v0;
    int v1;
    if ((int)(a1) != (int)(0)) {
        v0 = (u32)(a1->f_194);
        t0 = fn_00bc8a00((void*)(a1), (u32)(v0), (void*)(a2), (int)(16), (int)((int)a3));
        a0->f_300 = (u32)(t0);
        for (v1 = 0; v1 < 16; v1++) {
            fn_00bc8110((void*)(a1), (u32)(v0), (void*)((char*)a0->f_300 + (int)(v1) * 1), (int)(1), (int)(0));
            fn_00bc8680((void*)(a1), (u32)(v0), (void*)((char*)a0->f_300 + (int)(v1) * 1), (float)(1.0f));
            FIELD(void*, (char*)a0 + (int)(v1) * 48, 0) = (void*)((char*)a0->f_300 + (int)(v1) * 1);
        }
    }
}

}
