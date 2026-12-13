#include "wkc2.h"

extern "C" {

void fn_00bc8090(void*);

struct unk_008cff9c_a0 {
    char pad_0[36];
    u32 b_24_0 : 6;
    bool b_24_6 : 1;
    u32 b_24_7 : 25;
    char pad_28[4];
    u8 f_2c;
    char pad_2d[27];
    u32 f_48;
    char pad_4c[24];
    u16 f_64;
    char pad_66[14];
    u8 f_74;
};
int fn_008cff9c(unk_008cff9c_a0* a0) {
    fn_00bc8090((void*)((&a0->f_2c)));
    a0->f_48 = (u32)(8);
    a0->f_74 = (u8)(1);
    if (!a0->b_24_6) {
        a0->f_64 = (u16)(5);
    }
    return (int)(1);
}

}
