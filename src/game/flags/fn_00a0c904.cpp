#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00a0c6c4(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00a0c904_gm2c3c;
struct unk_00a0c904_gm2c40;
struct unk_00a0c904_gm2c40_0;
struct unk_00a0c904_gm2c3c {
    char pad_0[372];
    u32 f_174;
};
struct unk_00a0c904_gm2c40 {
    unk_00a0c904_gm2c40_0* f_0;
};
struct unk_00a0c904_gm2c40_0 {
    char pad_0[248];
    u32 f_f8;
};
extern unk_00a0c904_gm2c40 g_00a0c904_0;
extern unk_00a0c904_gm2c3c g_00a0c904_1;
int fn_00a0c904(void) {
    int t0;
    u32 v0;
    int v11;
    if ((int)((&g_00a0c904_0)->f_0->f_f8) != (int)(0)) {
        v0 = (u32)((&g_00a0c904_0)->f_0->f_f8);
        v11 = (int)(0);
        do {
            if ((int)(FIELD(u32, (int)((u32)(v11) << 2) + (int)((&g_00a0c904_1)->f_174), 0)) != (int)(0)) {
                t0 = stub_00a0c6c4((int)(v11));
            }
            v0 = (u32)((&g_00a0c904_0)->f_0->f_f8);
            v11 = (int)(v11 + 1);
        } while ((u32)(v0) > (u32)(v11));
    }
    return (int)(0);
}

}
