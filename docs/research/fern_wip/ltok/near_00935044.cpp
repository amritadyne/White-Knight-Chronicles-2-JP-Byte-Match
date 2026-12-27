// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00b60a50(void*, void*);
void* fn_00bcbd30(u32);
bool fn_00bcbd40(void*);
int fn_00bcbd50(void*);
void* fn_00bcbd60(void*, u16);

struct unk_00935044_a0 {
    char pad_0[16];
    u32 f_10;
};
int fn_00935044(unk_00935044_a0* a0, int a1, void* a2) {
    void* t0;
    int t1;
    int t2;
    void* t3;
    int t4;
    u32 v0;
    int v1;
    t0 = fn_00bcbd30((u32)(a0->f_10));
    t1 = fn_00bcbd40((void*)(t0));
    if ((u32)((u32)(a1) & 0xffff) >= (u32)(t1)) {
        return (int)((int)65535);
    }
    v0 = (u32)(a0->f_10);
    t2 = fn_00bcbd50((void*)((int)(FIELD(u32, FIELD(u32, FIELD(u32, t0, 4), 0), 0)) + (int)(FIELD(u32, (int)((u32)((u32)(a1) & 0xffff) << 2) + (int)(FIELD(u32, FIELD(u32, FIELD(u32, t0, 8), 0), 0)), 0))));
    t3 = fn_00bcbd60((void*)(v0), (u16)((u16)t2));
    if ((int)(FIELD(u32, t3, 44)) != (int)(0)) {
        v1 = (int)((int)(FIELD(u32, FIELD(u32, FIELD(u32, t3, 44) + 4, 4), 0)) + (int)(FIELD(u32, FIELD(u32, t3, 44) + 4, 0)));
    } else {
        v1 = (int)(0);
    }
    t4 = fn_00b60a50((void*)(v1), (void*)(a2));
    return (int)((int)((u32)(t4) & 0xffff));
}

}
