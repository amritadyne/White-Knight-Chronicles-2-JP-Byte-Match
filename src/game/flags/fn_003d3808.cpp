#include "wkc2.h"

extern "C" {

void fn_00bc2f30(u32, int, u32);

struct unk_003d3808_a0_8;
struct unk_003d3808_a0_8 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
};
struct unk_003d3808_a0 {
    char pad_0[4];
    u32 f_4;
    unk_003d3808_a0_8* f_8;
};
int fn_003d3808(unk_003d3808_a0* a0) {
    fn_00bc2f30((u32)(a0->f_4), (int)(0), (u32)(35872));
    a0->f_8->f_8 = (u32)(0);
    a0->f_8->f_0 = (u32)(0);
    a0->f_8->f_4 = (u32)(0);
    return (int)(1);
}

}
