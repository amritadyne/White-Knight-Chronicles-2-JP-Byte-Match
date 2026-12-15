#include "wkc2.h"

extern "C" {

float fn_00041b94(void*);

struct unk_00524230_a2_0;
struct unk_00524230_a2_0 {
    char pad_0[144];
    float f_90;
    float f_94;
    float f_98;
    float f_9c;
};
struct unk_00524230_a0 {
    char pad_0[24];
    u8 f_18;
};
struct unk_00524230_a2 {
    unk_00524230_a2_0* f_0;
};
int fn_00524230(unk_00524230_a0* a0, int a1, unk_00524230_a2* a2) {
    float t0;
    float t1;
    float t2;
    float t3;
    float t4;
    float t5;
    unk_00524230_a2_0* v0;
    int v1;
    void* v13;
    int v14;
    void* v26;
    v0 = (unk_00524230_a2_0*)(a2->f_0);
    v13 = (void*)(a0);
    for (v1 = 0; v1 < 3; v1++) {
        t0 = fn_00041b94((void*)(v13));
        FIELD(float, (char*)v0 + (int)(v1) * 4, 116) = t0;
        v13 = (void*)((char*)v13 + 8);
    }
    v26 = (void*)((&a0->f_18));
    for (v14 = 0; v14 < 3; v14++) {
        t1 = fn_00041b94((void*)(v26));
        FIELD(float, (char*)v0 + (int)(v14) * 4, 128) = t1;
        v26 = (void*)((char*)v26 + 8);
    }
    t2 = fn_00041b94((void*)((char*)(&a0->f_18) + 24));
    v0->f_90 = t2;
    t3 = fn_00041b94((void*)((char*)(&a0->f_18) + 32));
    v0->f_94 = t3;
    t4 = fn_00041b94((void*)((char*)(&a0->f_18) + 40));
    v0->f_98 = t4;
    t5 = fn_00041b94((void*)((char*)(&a0->f_18) + 48));
    v0->f_9c = t5;
    return (int)(0);
}

}
