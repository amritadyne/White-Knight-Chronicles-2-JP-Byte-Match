#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_008b360c(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static int __attribute__((noinline)) stub_008b489c(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
int fn_00bc8520(u32, void*, int);

struct unk_008b4c58_gm648c;
struct unk_008b4c58_a0_24;
struct unk_008b4c58_gm648c_0;
struct unk_008b4c58_gm648c_0_6c;
struct unk_008b4c58_gm648c_0_6c_8;
struct unk_008b4c58_gm648c {
    unk_008b4c58_gm648c_0* f_0;
};
struct unk_008b4c58_a0_24 {
    char pad_0[4400];
    u64 f_1130;
};
struct unk_008b4c58_gm648c_0 {
    char pad_0[108];
    unk_008b4c58_gm648c_0_6c* f_6c;
};
struct unk_008b4c58_gm648c_0_6c {
    char pad_0[8];
    unk_008b4c58_gm648c_0_6c_8* f_8;
};
struct unk_008b4c58_gm648c_0_6c_8 {
    char pad_0[264];
    u32 f_108;
};
struct unk_008b4c58_a0 {
    char pad_0[36];
    unk_008b4c58_a0_24* f_24;
};
extern unk_008b4c58_gm648c g_008b4c58_0;
extern char g_008b4c58_1[];
int fn_008b4c58(unk_008b4c58_a0* a0, int a1, int a2) {
    int t1;
    int t2;
    stub_008b360c((void*)(a0), (int)(a2));
    t1 = stub_008b489c((void*)(a0), (int)(a2));
    if ((int)((u32)((a0->f_24->f_1130 >> 23) & 0x1)) == (int)(0)) {
        t2 = fn_00bc8520((u32)((&g_008b4c58_0)->f_0->f_6c->f_8->f_108), (void*)(g_008b4c58_1), (int)(0));
    }
    return (int)(1);
}

}
