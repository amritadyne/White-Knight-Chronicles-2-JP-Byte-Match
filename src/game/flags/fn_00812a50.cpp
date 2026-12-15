#include "wkc2.h"

extern "C" {

void* fn_00048e64(void*, u32, int);
void fn_0004dfc8(void*, u32, void*, int, u32);

struct unk_00812a50_a0 {
    char pad_0[1076];
    u32 f_434;
};
struct unk_00812a50_a1 {
    char pad_0[404];
    u32 f_194;
};
void fn_00812a50(unk_00812a50_a0* a0, unk_00812a50_a1* a1, int a2) {
    void* t0;
    u32 v0;
    int v1;
    v0 = (u32)(a1->f_194);
    for (v1 = 0; v1 < 5; v1++) {
        t0 = fn_00048e64((void*)(a1), (u32)(a0->f_434), (int)(200));
        fn_0004dfc8((void*)(a1), (u32)(v0), (void*)((char*)t0 + (int)(v1) * 1), (int)(1), (u32)(((u32)(__builtin_abs((int)((u32)(a2) ^ (u32)((int)(v1) * 1))) + -1) >> 31)));
    }
}

}
