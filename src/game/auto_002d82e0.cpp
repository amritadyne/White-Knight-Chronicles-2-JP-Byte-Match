#include "wkc2.h"

extern "C" {


struct unk_002d8d64_a0_0;
struct unk_002d8d64_a0_0_0;
struct unk_002d8d64_a0_0_0_0;
struct unk_002d8d64_a0_0 {
    unk_002d8d64_a0_0_0* f_0;
};
struct unk_002d8d64_a0_0_0 {
    unk_002d8d64_a0_0_0_0* f_0;
};
struct unk_002d8d64_a0_0_0_0 {
    char pad_0[20];
    u32 f_14;
};
struct unk_002d8d64_a0 {
    unk_002d8d64_a0_0* f_0;
};
void* fn_002d8d64(unk_002d8d64_a0* a0) {
    unk_002d8d64_a0_0_0_0* p = a0->f_0->f_0->f_0;
    if (p->f_14 == (u32)-1) return 0;
    return (char*)p + *(u32*)((char*)p + p->f_14 + 16);
}



struct unk_002d8b2c_a0_0;
struct unk_002d8b2c_a0_0_0;
struct unk_002d8b2c_a0_0_0_0;
struct unk_002d8b2c_a0_0 {
    unk_002d8b2c_a0_0_0* f_0;
};
struct unk_002d8b2c_a0_0_0 {
    unk_002d8b2c_a0_0_0_0* f_0;
};
struct unk_002d8b2c_a0_0_0_0 {
    char pad_0[20];
    u32 f_14;
};
struct unk_002d8b2c_a0 {
    unk_002d8b2c_a0_0* f_0;
};
int fn_002d8b2c(unk_002d8b2c_a0* a0) {
    unk_002d8b2c_a0_0_0_0* p = a0->f_0->f_0->f_0;
    if ((int)p->f_14 != -1) return *(u16*)((char*)p + (int)p->f_14 + 14);
    return 0;
}



struct unk_002d8af0_a0_0;
struct unk_002d8af0_a0_0_0;
struct unk_002d8af0_a0_0_0_0;
struct unk_002d8af0_a0_0 {
    unk_002d8af0_a0_0_0* f_0;
};
struct unk_002d8af0_a0_0_0 {
    unk_002d8af0_a0_0_0_0* f_0;
};
struct unk_002d8af0_a0_0_0_0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[4];
    u32 f_18;
};
struct unk_002d8af0_a0 {
    unk_002d8af0_a0_0* f_0;
};
u32 fn_002d8af0(unk_002d8af0_a0* a0, int a1) {
    char* p = (char*)a0->f_0->f_0->f_0;
    int stride = *(int*)(p + ((unk_002d8af0_a0_0_0_0*)p)->f_10 + 8);
    return *(u32*)((a1 * stride + (int)((unk_002d8af0_a0_0_0_0*)p)->f_18) + (int)p);
}

}
