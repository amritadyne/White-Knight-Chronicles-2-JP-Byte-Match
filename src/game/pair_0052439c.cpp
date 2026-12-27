#include "wkc2.h"

extern "C" {

float fn_00041b94(void*);

struct unk_0052439c_a2_0;
struct unk_0052439c_a2_0 {
    signed char pad_0[272];
    float f_110;
    float f_114;
    float f_118;
    float f_11c;
    float f_120;
    float f_124;
    float f_128;
    float f_12c;
    float f_130;
};
struct unk_0052439c_a0 {
    char pad_0[24];
    int f_18;
};
struct unk_0052439c_a2 {
    unk_0052439c_a2_0* f_0;
};
bool fn_0052439c(unk_0052439c_a0* a0, u16 a1, unsigned a2_, vector float q0, vector float q1, vector float q2, vector float q3, vector float q4, vector float q5, vector float q6, vector float q7, vector float q8, vector float q9, vector float q10, vector float q11) {
    unk_0052439c_a2* a2 = (unk_0052439c_a2*)a2_;
    float t0;
    float t1;
    float t2;
    float t3;
    float t4;
    float t5;
    float t6;
    float t7;
    float t8;
    float t9;
    float t10;
    int v1;
    unk_0052439c_a2_0* v0;
    void* v13;
    v0 = (unk_0052439c_a2_0*)(a2->f_0);
    int v26;
    void* v38;
    if ((int)(a1) != (int)(15)) {
        return (0);
    }
    v13 = (void*)(a0);
    for (v1 = 0; 3 != v1; v1++) {
        t0 = fn_00041b94((void*)(v13));
        FIELD(float, (char*)v0 + (int)(v1) * 4, 240) = t0;
        v13 = (void*)((char*)v13 + 8);
    }
    v38 = (void*)((&a0->f_18));
    for (v26 = 0; 3 > v26; ++v26) {
        t1 = fn_00041b94((void*)(v38));
        FIELD(float, (char*)v0 + (s16)(v26) * 4, 256) = t1;
        v38 = (void*)((char*)v38 + 8);
    }
    t2 = fn_00041b94((void*)((char*)(&a0->f_18) + 24));
    v0->f_110 = t2;
    t3 = fn_00041b94((void*)((char*)(&a0->f_18) + 32));
    v0->f_118 = t3;
    t4 = fn_00041b94((void*)((char*)(&a0->f_18) + 40));
    v0->f_114 = t4;
    t5 = fn_00041b94((void*)((char*)(&a0->f_18) + 48));
    v0->f_11c = t5;
    t6 = fn_00041b94((void*)((char*)(&a0->f_18) + 56));
    v0->f_120 = t6;
    t7 = fn_00041b94((void*)((char*)(&a0->f_18) + 64));
    v0->f_124 = t7;
    t8 = fn_00041b94((void*)((char*)(&a0->f_18) + 72));
    v0->f_128 = t8;
    t9 = fn_00041b94((void*)((char*)(&a0->f_18) + 80));
    v0->f_12c = t9;   t10; t10 = fn_00041b94((void*)((char*)(&a0->f_18) + 88));
    v0->f_130 = t10;
    return (int)(0);}

}
