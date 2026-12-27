// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_00bc8110(void*, u32, void*, int, int);

struct unk_008348d0_l;
struct unk_008348d0_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
struct unk_008348d0_a0 {
    char pad_0[272];
    u8 f_110;
};
void* fn_008348d0(unk_008348d0_a0* a0, vector float q0, vector float q1, vector float q2, vector float q3, vector float q4, vector float q5, vector float q6, vector float q7, vector float q8, vector float q9, vector float q10, vector float q11) {
    int t0;
    unk_008348d0_l l;
    u32 v0;
    void* v2;
    int v4;
    void* v12;
    void* v25;
    if ((int)((&a0->f_110)) != (int)(0)) {
        l.f_4 = (u32)(2);
        l.f_8 = (u32)(3);
        l.f_c = (u32)(-1);
        l.f_0 = (u32)(-1);
        v0 = (u32)(((u32*)(&a0->f_110))[101]);
        v2 = (void*)((&a0->f_110));
        v4 = (int)(2);
        v12 = (void*)((&l.f_4));
        do {
            t0 = fn_00bc8110((void*)((&a0->f_110)), (u32)(v0), (void*)(v4), (int)(16), (int)(1));
            v2 = (void*)(t0);
            v4 = (int)(FIELD(u32, (char*)v12 + 4, 0));
            v12 = (void*)((char*)v12 + 4);
        } while ((int)(v4) >= (int)(0));
        v25 = (void*)(v2);
    } else {
        v25 = (void*)((&a0->f_110));
    }
    return (void*)(v25);
}

}
