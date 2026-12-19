#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0046f168(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }

struct unk_0046f234_gm9b4;
struct unk_0046f234_gm9b4_0;
struct unk_0046f234_gm9b4_0_0;
struct unk_0046f234_gm9b4 {
    unk_0046f234_gm9b4_0* f_0;
};
struct unk_0046f234_gm9b4_0 {
    unk_0046f234_gm9b4_0_0* f_0;
};
struct unk_0046f234_gm9b4_0_0 {
    char pad_0[24];
    u32 f_18;
};
extern unk_0046f234_gm9b4 g_0046f234_0;
int fn_0046f234(void) {
    int t0;
    int v0;
    t0 = stub_0046f168();
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        (&g_0046f234_0)->f_0->f_0->f_18 = (u32)((u32)((&g_0046f234_0)->f_0->f_0->f_18) | 0x20000000);
        v0 = (int)(1);
    } else {
        v0 = (int)(0);
    }
    return (int)(v0);
}

}
