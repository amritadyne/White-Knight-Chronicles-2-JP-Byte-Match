// flags -O3 -fno-strict-aliasing -fno-exceptions
#include "wkc2.h"

extern "C" {

void* fn_010212d0(void*, void*, void*);

struct unk_00feb868_l;
struct unk_00feb868_l {
    vec f_0;
    vec f_10;
};
struct unk_00feb868_a0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[108];
    u8 f_80;
    char pad_81[47];
    u32 f_b0;
};
struct unk_00feb868_a1 {
    vec f_0;
    vec f_10;
};
void fn_00feb868(unk_00feb868_a0* a0, unk_00feb868_a1* a1, vector float q0, vector float q1, vector float q2, vector float q3, vector float q4, vector float q5, vector float q6, vector float q7, vector float q8, vector float q9, vector float q10, vector float q11) {
    unk_00feb868_l l;
    void* v0;
    void* v11;
    int v13;
    int v14;
    void* v27;
    a1->f_0 = (vector float){0, 0, 0, 0};
    a1->f_10 = (vector float){0, 0, 0, 0};
    if ((int)(a0->f_10) > (int)(0)) {
        v0 = (void*)((&l));
        v11 = (void*)(a1);
        v13 = (int)(0);
        v14 = (int)(0);
        do {
            v27 = (void*)((int)((u32)(v13) << 5) + (int)(a0->f_b0));
            fn_010212d0((void*)((&l)), (void*)((int)(v14) + (int)(((u32*)(&a0->f_80))[0])), (void*)(v11));
            l.f_10 = vec_sub(FIELD(vec, v27, 16), l.f_10);
            l.f_0 = vec_sub(FIELD(vec, v27, 0), l.f_0);
            fn_010212d0((void*)((char*)v11 + 32), (void*)(((int)(v14) + (int)(((u32*)(&a0->f_80))[0])) + 192), (void*)((&l)));
            v0 = (void*)(a0->f_10);
            v11 = (void*)((char*)v11 + 32);
            v13 = (int)(v13 + 1);
            v14 = (int)(v14 + 960);
        } while ((int)(v0) > (int)(v13));
    }
}

}
