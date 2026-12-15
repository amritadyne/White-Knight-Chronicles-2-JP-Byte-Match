#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_002e3494(void* p0, int p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
int fn_003e0b1c(void*, void*, int);

struct unk_002f5644_gm23bc;
struct unk_002f5644_gm23d0;
struct unk_002f5644_gm23bc_0;
struct unk_002f5644_gm23d0_0;
struct unk_002f5644_gm23bc_0_6c;
struct unk_002f5644_gm23d0_0_4;
struct unk_002f5644_gm23bc_0_6c_8;
struct unk_002f5644_gm23bc_0_6c_8_128;
struct unk_002f5644_gm23bc_0_6c_8_128_8;
struct unk_002f5644_gm23bc {
    unk_002f5644_gm23bc_0* f_0;
};
struct unk_002f5644_gm23d0 {
    unk_002f5644_gm23d0_0* f_0;
};
struct unk_002f5644_gm23bc_0 {
    char pad_0[108];
    unk_002f5644_gm23bc_0_6c* f_6c;
};
struct unk_002f5644_gm23d0_0 {
    char pad_0[4];
    unk_002f5644_gm23d0_0_4* f_4;
};
struct unk_002f5644_gm23bc_0_6c {
    char pad_0[8];
    unk_002f5644_gm23bc_0_6c_8* f_8;
};
struct unk_002f5644_gm23d0_0_4 {
    char pad_0[4320];
    u32 f_10e0;
};
struct unk_002f5644_gm23bc_0_6c_8 {
    char pad_0[264];
    u32 f_108;
    char pad_10c[28];
    unk_002f5644_gm23bc_0_6c_8_128* f_128;
};
struct unk_002f5644_gm23bc_0_6c_8_128 {
    char pad_0[8];
    unk_002f5644_gm23bc_0_6c_8_128_8* f_8;
};
struct unk_002f5644_gm23bc_0_6c_8_128_8 {
    char pad_0[2972];
    u8 f_b9c;
    u8 f_b9d;
};
extern unk_002f5644_gm23d0 g_002f5644_0;
extern unk_002f5644_gm23bc g_002f5644_1;
extern char g_002f5644_2[];
void fn_002f5644(void* a0) {
    int t0;
    unk_002f5644_gm23bc_0_6c_8_128_8* v3;
    unk_002f5644_gm23bc_0_6c_8_128* v4;
    unk_002f5644_gm23bc_0_6c_8_128_8* v6;
    if ((int)((&g_002f5644_0)->f_0->f_4) != (int)(0)) {
        (&g_002f5644_0)->f_0->f_4->f_10e0 = (u32)((u32)((&g_002f5644_0)->f_0->f_4->f_10e0) | 0x1000);
    }
    if ((int)((&g_002f5644_1)->f_0->f_6c->f_8) != (int)(0)) {
        if ((int)((&g_002f5644_1)->f_0->f_6c->f_8->f_108) != (int)(0)) {
            t0 = fn_003e0b1c((void*)((&g_002f5644_1)->f_0->f_6c->f_8->f_108), (void*)(g_002f5644_2), (int)(0));
        }
    }
    v3 = (unk_002f5644_gm23bc_0_6c_8_128_8*)((&g_002f5644_1)->f_0->f_6c->f_8->f_128->f_8);
    v4 = (unk_002f5644_gm23bc_0_6c_8_128*)((&g_002f5644_1)->f_0->f_6c->f_8->f_128);
    v3->f_b9c = (u8)(0);
    v6 = (unk_002f5644_gm23bc_0_6c_8_128_8*)(v4->f_8);
    v6->f_b9d = (u8)(0);
    stub_002e3494((void*)(a0), (int)(303), (int)(0));
}

}
