#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_004a0c54(void* p0, void* p1, u32 p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

struct unk_004a0de0_gm6a0;
struct unk_004a0de0_gm6a0_0;
struct unk_004a0de0_gm6a0 {
    unk_004a0de0_gm6a0_0* f_0;
};
struct unk_004a0de0_gm6a0_0 {
    char pad_0[96];
    u32 f_60;
    char pad_64[4];
    u32 f_68;
    u32 f_6c;
    char pad_70[4048];
    u8 f_1040;
};
extern unk_004a0de0_gm6a0 g_004a0de0_0;
int fn_004a0de0(void) {
    int t0;
    void* v0;
    int v2;
    int v3;
    if ((int)((&g_004a0de0_0)->f_0->f_1040) != (int)(0)) {
        v0 = (void*)((&g_004a0de0_0)->f_0->f_6c);
        if ((int)((&g_004a0de0_0)->f_0->f_60) != (int)(0)) {
            t0 = stub_004a0c54((void*)((&g_004a0de0_0)->f_0), (void*)(v0), (u32)((&g_004a0de0_0)->f_0->f_68));
            v2 = (int)(1);
        } else {
            v2 = (int)(0);
        }
        v3 = (int)(v2);
    } else {
        v3 = (int)(0);
    }
    return (int)(v3);
}

}
