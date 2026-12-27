// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_000f9420(int p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
u32 fn_003f49ac(u32);
void* fn_003f4c58_2(u32);
int fn_003f4c58(u32);

struct unk_00106224_gm69ac;
struct unk_00106224_gm69ac_0;
struct unk_00106224_gm69ac_0_6c;
struct unk_00106224_gm69ac_0_6c_8;
struct unk_00106224_gm69ac {
    unk_00106224_gm69ac_0* f_0;
};
struct unk_00106224_gm69ac_0 {
    char pad_0[108];
    unk_00106224_gm69ac_0_6c* f_6c;
};
struct unk_00106224_gm69ac_0_6c {
    char pad_0[8];
    unk_00106224_gm69ac_0_6c_8* f_8;
};
struct unk_00106224_gm69ac_0_6c_8 {
    char pad_0[284];
    u32 f_11c;
};
extern unk_00106224_gm69ac g_00106224_0;
void fn_00106224(int a0) {
    int t0;
    int t1;
    void* t3;
    u32 v0;
    int v1;
    int v2;
    int v4;
    t0 = (int)stub_000f9420((int)(a0), (int)(10));
    if ((int)(t0) != (int)(0)) {
        v0 = (u32)((&g_00106224_0)->f_0->f_6c->f_8->f_11c);
        t1 = fn_003f49ac((u32)(v0));
        v2 = (int)(t1);
        v4 = (int)(0);
        for (;;) {
            if ((int)(FIELD(u32, v2, 0)) < (int)(0)) {
                if ((int)(((u32)(FIELD(u32, v2, 0)) >> 17) & 0x1) == (int)(0)) {
                    fn_003f4c58((u32)(v0));
                    return;
                }
            }
            v1 = (int)((u32)(v4 + 1) & 0xffff);
            v4 = (int)(v4 + 1);
            v2 = (int)((char*)v2 + 120);
            if ((int)(v1) == (int)(16)) {
                break;
            }
        }
        t3 = fn_003f4c58_2((u32)(v0));
        if ((int)(t3) != (int)(0)) {
            FIELD(u32, t3, 100) = (u32)(0);
        }
    }
}

}
