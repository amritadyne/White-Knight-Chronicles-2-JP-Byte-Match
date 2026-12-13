#include "wkc2.h"

extern "C" {


struct unk_002d9cfc_a0_0;
struct unk_002d9cfc_a0_0_0;
struct unk_002d9cfc_a0_0_0_0;
struct unk_002d9cfc_a0_0 {
    unk_002d9cfc_a0_0_0* f_0;
};
struct unk_002d9cfc_a0_0_0 {
    unk_002d9cfc_a0_0_0_0* f_0;
};
struct unk_002d9cfc_a0_0_0_0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[20];
    u32 f_28;
};
struct unk_002d9cfc_a0 {
    unk_002d9cfc_a0_0* f_0;
};
u32 fn_002d9cfc(unk_002d9cfc_a0* a0, int a1) {
    char* p = (char*)a0->f_0->f_0->f_0;
    int stride = *(int*)(p + ((unk_002d9cfc_a0_0_0_0*)p)->f_10 + 20);
    return *(u32*)((a1 * stride + (int)((unk_002d9cfc_a0_0_0_0*)p)->f_28) + (int)p);
}



struct unk_002d9b30_a0_0;
struct unk_002d9b30_a0_0_0;
struct unk_002d9b30_a0_0_0_0;
struct unk_002d9b30_a0_0 {
    unk_002d9b30_a0_0_0* f_0;
};
struct unk_002d9b30_a0_0_0 {
    unk_002d9b30_a0_0_0_0* f_0;
};
struct unk_002d9b30_a0_0_0_0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[16];
    u32 f_24;
};
struct unk_002d9b30_a0 {
    unk_002d9b30_a0_0* f_0;
};
u32 fn_002d9b30(unk_002d9b30_a0* a0, int a1) {
    char* p = (char*)a0->f_0->f_0->f_0;
    int stride = *(int*)(p + ((unk_002d9b30_a0_0_0_0*)p)->f_10 + 16);
    return *(u32*)((a1 * stride + (int)((unk_002d9b30_a0_0_0_0*)p)->f_24) + (int)p);
}



struct unk_002d96a4_a0_0;
struct unk_002d96a4_a0_0_0;
struct unk_002d96a4_a0_0_0_0;
struct unk_002d96a4_a0_0 {
    unk_002d96a4_a0_0_0* f_0;
};
struct unk_002d96a4_a0_0_0 {
    unk_002d96a4_a0_0_0_0* f_0;
};
struct unk_002d96a4_a0_0_0_0 {
    char pad_0[16];
    u32 f_10;
    char pad_14[28];
    u32 f_30;
};
struct unk_002d96a4_a0 {
    unk_002d96a4_a0_0* f_0;
};
u8 fn_002d96a4(unk_002d96a4_a0* a0, int a1) {
    char* p = (char*)a0->f_0->f_0->f_0;
    int stride = *(int*)(p + ((unk_002d96a4_a0_0_0_0*)p)->f_10 + 32);
    return *(u8*)(((u16)a1 * stride + (int)((unk_002d96a4_a0_0_0_0*)p)->f_30) + (int)p);
}



struct unk_002dabf8_a0_0;
struct unk_002dabf8_a0_0_0;
struct unk_002dabf8_a0_0 {
    unk_002dabf8_a0_0_0* f_0;
};
struct unk_002dabf8_a0_0_0 {
    u32 f_0;
};
struct unk_002dabf8_a0 {
    unk_002dabf8_a0_0* f_0;
    u32 f_4;
};
u32 fn_002dabf8(unk_002dabf8_a0* a0, int a1) {
    char* p = (char*)((int)a0->f_4 + (int)a0->f_0->f_0->f_0);
    int stride = *(int*)(p + *(u32*)(p + 16) + 16);
    return *(u32*)((a1 * stride + (int)*(u32*)(p + 20)) + (int)p);
}
}
