// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00a40438(void*, u16);

struct unk_00a771a0_a0_0;
struct unk_00a771a0_a0_0 {
    char pad_0[2];
    u8 f_2;
};
struct unk_00a771a0_a0 {
    unk_00a771a0_a0_0* f_0;
    u32 f_4;
};
int fn_00a771a0(unk_00a771a0_a0* a0, int a1) {
    int t0;
    int t1;
    unk_00a771a0_a0_0* v0;
    if ((u32)(a0) != (u32)(0)) {
        if ((int)(a0->f_0) != (int)(0)) {
            if ((u32)(a0->f_4) > (u32)(3)) {
                if ((u32)(a1) > (u32)(8)) {
                    return (int)(-1);
                }
                v0 = (unk_00a771a0_a0_0*)(a0->f_0);
                t0 = (int)fn_00a40438((void*)(v0), (u16)((u16)a1));
                if ((int)(t0) != (int)(0)) {
                    return (int)(-1);
                }
                t1 = (int)fn_00a40438((void*)((&v0->f_2)), (u16)(0));
                if ((int)(t1) != (int)(0)) {
                    return (int)(-1);
                }
                return (int)(4);
            }
        }
    }
    return (int)(-1);
}

}
