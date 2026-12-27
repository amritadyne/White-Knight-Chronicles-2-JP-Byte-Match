#include "wkc2.h"


extern "C" {

int fn_0013bd80(void*);

struct unk_001246f0_r4dd0 {
    char pad_0[4];
    bool f_4;
    char pad_5[3];
    u32 f_8;
    char pad_c[28];
};
struct unk_001246f0_a0 {
    char pad_0[19920];
    unk_001246f0_r4dd0 r_4dd0[10];
};
void fn_001246f0(unk_001246f0_a0* a0, int a1) {
    int t0;
    int v0;
    for (v0 = 0; v0 < 10; v0++) {
        if ((int)((char*)(&a0->r_4dd0[v0]) + 12) == a1) {
            t0 = fn_0013bd80((void*)(((void*)((char*)(&a0->r_4dd0[v0]) + 12))));
            a0->r_4dd0[v0].f_8 = (u32)(0);
            a0->r_4dd0[v0].f_4 = (bool)(0);
            return;
        }
    }
    return;
}

}
