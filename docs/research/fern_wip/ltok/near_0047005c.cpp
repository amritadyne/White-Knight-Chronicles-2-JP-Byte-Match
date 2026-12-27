// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00bc2f30(void*, int, int);

struct unk_0047005c_a0 {
    u32 f_0;
    char pad_4[8];
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
    char pad_1c[4];
    u32 f_20;
    u8 f_24;
    char pad_25[71];
    u8 f_6c;
    char pad_6d[71];
    u8 f_b4;
    char pad_b5[71];
    u32 f_fc;
    u8 f_100;
    char pad_101[71];
    u8 f_148;
    char pad_149[71];
    u8 f_190;
    char pad_191[71];
    u32 f_1d8;
    u8 f_1dc;
    char pad_1dd[71];
    u8 f_224;
    char pad_225[71];
    u8 f_26c;
};
void fn_0047005c(unk_0047005c_a0* a0) {
    a0->f_20 = (u32)(0);
    fn_00bc2f30((void*)((&a0->f_24)), (int)(0), (int)(72));
    fn_00bc2f30((void*)((&a0->f_6c)), (int)(0), (int)(72));
    fn_00bc2f30((void*)((&a0->f_b4)), (int)(0), (int)(72));
    a0->f_fc = (u32)(0);
    fn_00bc2f30((void*)((&a0->f_100)), (int)(0), (int)(72));
    fn_00bc2f30((void*)((&a0->f_148)), (int)(0), (int)(72));
    fn_00bc2f30((void*)((&a0->f_190)), (int)(0), (int)(72));
    a0->f_1d8 = (u32)(0);
    fn_00bc2f30((void*)((&a0->f_1dc)), (int)(0), (int)(72));
    fn_00bc2f30((void*)((&a0->f_224)), (int)(0), (int)(72));
    fn_00bc2f30((void*)((&a0->f_26c)), (int)(0), (int)(72));
    a0->f_18 = (u32)(0);
    a0->f_0 = (u32)(0);
    a0->f_c = (u32)(0);
    a0->f_10 = (u32)(0);
    a0->f_14 = (u32)(0);
}

}
