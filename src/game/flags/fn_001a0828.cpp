#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_001a07a8(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_001a0828_a0 {
    char pad_0[204];
    u32 f_cc;
    char pad_d0[24];
    u32 f_e8;
    char pad_ec[32];
    u32 f_10c;
};
int fn_001a0828(unk_001a0828_a0* a0) {
    int t0;
    int v0;
    int v2;
    int v5;
    t0 = stub_001a07a8((int)((int)((u32)(a0->f_10c) << 4) * (int)(a0->f_cc)), (int)(16));
    a0->f_e8 = (u32)(t0);
    if ((int)(t0) != (int)(0)) {
        if ((int)((int)(a0->f_10c) * (int)(a0->f_cc)) != (int)(0)) {
            v0 = (int)((int)(a0->f_10c) * (int)(a0->f_cc));
            v2 = (int)(0);
            do {
                FIELD(vec, (int)((u32)(v2) << 4) + (int)(a0->f_e8), 0) = (vector float){0, 0, 0, 0};
                v0 = (int)((int)(a0->f_10c) * (int)(a0->f_cc));
                v2 = (int)(v2 + 1);
            } while ((u32)(v0) > (u32)(v2));
        }
        v5 = (int)(1);
    } else {
        v5 = (int)(0);
    }
    return (int)(v5);
}

}
