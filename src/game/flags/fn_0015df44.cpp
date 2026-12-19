#include "wkc2.h"

extern "C" {

int fn_00032e9c(u32);
int fn_00032f00(u32);

struct unk_0015df44_a2_0;
struct unk_0015df44_a2_0 {
    u32 f_0;
};
struct unk_0015df44_a2 {
    unk_0015df44_a2_0* f_0;
};
void fn_0015df44(int a0, int a1, unk_0015df44_a2* a2) {
    int t0;
    int t1;
    if ((int)(((int)((u32)(a1) << 2) + (int)(a0)) + 72) != (int)(a2)) {
        if ((int)(FIELD(u32, ((int)((u32)(a1) << 2) + (int)(a0)) + 72, 0)) != (int)(0)) {
            t0 = fn_00032f00((u32)(FIELD(u32, FIELD(u32, ((int)((u32)(a1) << 2) + (int)(a0)) + 72, 0), 0)));
            FIELD(u32, ((int)((u32)(a1) << 2) + (int)(a0)) + 72, 0) = (u32)(0);
        }
        FIELD(void*, ((int)((u32)(a1) << 2) + (int)(a0)) + 72, 0) = (void*)(a2->f_0);
        if ((int)(a2->f_0) != (int)(0)) {
            t1 = fn_00032e9c((u32)(a2->f_0->f_0));
        }
    }
}

}
