#include "wkc2.h"

extern "C" {

void* fn_00032510(u32, void*);
int fn_00bc2f30(void*, int, u32);

struct unk_003f67b8_a1 {
    char pad_0[4];
    u32 f_4;
};
int fn_003f67b8(void* a0, unk_003f67b8_a1* a1) {
    void* t0;
    int t1;
    void* t2;
    int t3;
    if ((int)(a1->f_4) != (int)(0)) {
        t0 = fn_00032510((u32)(59216), (void*)(a1->f_4));
        if ((int)(t0) != (int)(0)) {
            t1 = fn_00bc2f30((void*)(t0), (int)(0), (u32)(59212));
        }
        FIELD(void*, a0, 4) = (void*)(t0);
        if ((int)(a1->f_4) != (int)(0)) {
            t2 = fn_00032510((u32)(43888), (void*)(a1->f_4));
            if ((int)(t2) != (int)(0)) {
                t3 = fn_00bc2f30((void*)(t2), (int)(0), (u32)(43882));
            }
            FIELD(void*, a0, 8) = (void*)(t2);
        }
    }
    fn_00bc2f30((void*)(FIELD(u32, a0, 4)), (int)(0), (u32)(59216));
    fn_00bc2f30((void*)(FIELD(u32, a0, 8)), (int)(0), (u32)(43888));
    return (int)(1);
}

}
