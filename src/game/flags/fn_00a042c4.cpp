#include "wkc2.h"

extern "C" {

int fn_009c08f0(void*, int, int, void*);
void* fn_009ef0ac(void*, int);
int fn_009ef560(void*, void*);

struct unk_00a042c4_a0 {
    char pad_0[52];
    u32 f_34;
};
int fn_00a042c4(unk_00a042c4_a0* a0, void* a1) {
    void* t0;
    void* t1;
    int t2;
    int t4;
    void* v0;
    u32 v1;
    int v13;
    t0 = fn_009ef0ac((void*)(a0), (int)(a0->f_34 + 1));
    v0 = (void*)(FIELD(u32, t0, 4));
    v1 = (u32)(FIELD(u32, FIELD(u32, t0, 4), 28));
    t1 = fn_009ef0ac((void*)(a0), (int)((int)a0->f_34));
    t2 = fn_009ef560((void*)(a0), (void*)(t1));
    if ((int)(v1) > (int)(0)) {
        v13 = (int)(0);
        do {
            fn_009ef560((void*)(a0), (void*)((int)((u32)(v13) << 3) + (int)(FIELD(u32, v0, 24))));
            v13 = (int)(v13 + 1);
        } while ((int)(v1) != (int)(v13));
    }
    t4 = fn_009c08f0((void*)(a0), (int)((int)v1), (int)(1), (void*)(a1));
    return (int)((int)((u32)((int)(t4) >> 31) | 0x1));
}

}
