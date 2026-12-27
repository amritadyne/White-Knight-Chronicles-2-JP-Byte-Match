// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00bc80a0(void*, int, int);

#include "wkc2_ppu.h"
struct unk_00aca3e8_a0 {
    char pad_0[8];
    u64 f_8;
    char pad_10[32];
    u32 f_30;
    char pad_34[8];
    u32 f_3c;
    u8 f_40;
    char pad_41[87];
    u32 f_98;
    char pad_9c[4];
    u32 f_a0;
    char pad_a4[4];
    u64 f_a8;
    u64 f_b0;
    u64 f_b8;
    u32 f_c0;
    char pad_c4[4];
    u64 f_c8;
    u32 f_d0;
    u32 f_d4;
    u32 f_d8;
};
void fn_00aca3e8(unk_00aca3e8_a0* a0) {
    a0->f_8 = (u64)(0);
    ((u64*)(&a0->f_8))[4] = (u64)(0);
    ((u64*)(&a0->f_8))[1] = (u64)(0);
    ((u64*)(&a0->f_8))[2] = (u64)(0);
    ((u64*)(&a0->f_8))[3] = (u64)(0);
    __lwsync();
    a0->f_30 = (u32)(0);
    a0->f_3c = (u32)(0);
    fn_00bc80a0((void*)((&a0->f_40)), (int)(0), (int)(88));
    __lwsync();
    a0->f_d8 = (u32)(0);
    a0->f_98 = (u32)(0);
    a0->f_a0 = (u32)(0);
    a0->f_a8 = (u64)(0);
    a0->f_b0 = (u64)(0);
    a0->f_b8 = (u64)(0);
    a0->f_c0 = (u32)(0);
    a0->f_c8 = (u64)(0);
    a0->f_d0 = (u32)(0);
    a0->f_d4 = (u32)(0);
}

}
