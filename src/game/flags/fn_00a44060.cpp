#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a43dd4(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00a44060_gm27ac;
struct unk_00a44060_gm27ac {
    char pad_0[9];
    u8 f_9;
    char pad_a[2];
    u8 f_c;
};
extern unk_00a44060_gm27ac g_00a44060_0;
void* fn_00a44060(void) {
    void* t0;
    if ((int)((&g_00a44060_0)->f_9) == (int)(0)) {
        return (void*)(1);
    }
    t0 = stub_00a43dd4((void*)((&(&g_00a44060_0)->f_c)));
    if ((int)(t0) != (int)(0)) {
        return (void*)(t0);
    }
    (&g_00a44060_0)->f_9 = (u8)(1);
    return (void*)(t0);
}

}
