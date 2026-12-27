// flags -O2
#include "wkc2.h"

extern "C" {

static bool __attribute__((noinline)) stub_00a5265c(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_00a52728_a0_78;
struct unk_00a52728_a0_78 {
    char pad_0[12];
    u32 f_c;
};
struct unk_00a52728_a0 {
    char pad_0[120];
    unk_00a52728_a0_78* f_78;
};
extern char g_00a52728_0[];
void* fn_00a52728(unk_00a52728_a0* a0, void* a1) {
    int t0;
    int t1;
    unk_00a52728_a0_78* v0;
    int v2;
    int v4;
    int v6;
    v0 = (unk_00a52728_a0_78*)(a0->f_78);
    t0 = stub_00a5265c((void*)(v0));
    if ((int)(t0) == (int)(1)) {
        if ((int)(v0->f_c) != (int)(0)) {
            if ((int)(FIELD(u32, g_00a52728_0, 0)) != (int)(0)) {
                t1 = ((int (*)(void))(FIELD(void*, FIELD(u32, g_00a52728_0, 0), 16)))();
                v2 = (int)(t1);
            } else {
                v2 = (int)(7);
            }
            v4 = (int)(v2);
        } else {
            v4 = (int)(3);
        }
        v6 = (int)(v4);
    } else {
        v6 = (int)(2);
    }
    return (void*)(v6);
}

}
