#include "wkc2.h"

extern "C" {


struct unk_002d88dc_a0_0;
struct unk_002d88dc_a0_0_0;
struct unk_002d88dc_a0_0_0_0;
struct unk_002d88dc_a0_0 {
    unk_002d88dc_a0_0_0* f_0;
};
struct unk_002d88dc_a0_0_0 {
    unk_002d88dc_a0_0_0_0* f_0;
};
struct unk_002d88dc_a0_0_0_0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[4];
    u32 f_18;
};
struct unk_002d88dc_a0 {
    unk_002d88dc_a0_0* f_0;
};
void* fn_002d88dc(unk_002d88dc_a0* a0, int a1, int a2) {
    return (void*)((char*)a0->f_0->f_0->f_0 + (int)(FIELD(u32, (char*)((char*)a0->f_0->f_0->f_0 + (int)((int)(a2) * (int)(FIELD(u32, (char*)a0->f_0->f_0->f_0 + (int)(a0->f_0->f_0->f_0->f_10), 12)))) + (int)(FIELD(u32, (char*)a0->f_0->f_0->f_0 + (int)((int)((int)(a1) * (int)(FIELD(u32, (char*)a0->f_0->f_0->f_0 + (int)(a0->f_0->f_0->f_0->f_10), 8))) + (int)(a0->f_0->f_0->f_0->f_18)), 8)), 0)));
}

}
