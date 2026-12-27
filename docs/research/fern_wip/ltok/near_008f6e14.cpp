// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_008f621c(int p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
int fn_00bcb850(void*);

struct unk_008f6e14_l;
struct unk_008f6e14_gm55c4;
struct unk_008f6e14_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
    u32 f_1c;
};
struct unk_008f6e14_gm55c4 {
    char pad_0[132];
    u32 f_84;
    u32 f_88;
    u32 f_8c;
    u32 f_90;
    u32 f_94;
    u32 f_98;
    u32 f_9c;
    u32 f_a0;
};
extern unk_008f6e14_gm55c4 g_008f6e14_0;
void* fn_008f6e14(int a0, int a1) {
    void* t0;
    void* t1;
    unk_008f6e14_l l;
    int v0;
    t0 = stub_008f621c((int)(a0), (int)(a1));
    t1 = (void*)fn_00bcb850((void*)(t0));
    if ((int)(t1) != (int)(0)) {
        l.f_0 = (u32)((&g_008f6e14_0)->f_84);
        l.f_4 = (u32)((&g_008f6e14_0)->f_88);
        l.f_8 = (u32)((&g_008f6e14_0)->f_8c);
        l.f_c = (u32)((&g_008f6e14_0)->f_90);
        l.f_10 = (u32)((&g_008f6e14_0)->f_94);
        l.f_14 = (u32)((&g_008f6e14_0)->f_98);
        l.f_18 = (u32)((&g_008f6e14_0)->f_9c);
        l.f_1c = (u32)((&g_008f6e14_0)->f_a0);
        for (v0 = 0; v0 < 4; v0++) {
            if ((int)(FIELD(u32, (char*)(&l) + (int)((u32)((int)(v0) * 1) << 3), 0)) == (int)(FIELD(u8, t1, 9))) {
                return (void*)(FIELD(u32, (char*)&l + (int)(((u32)((int)(v0) * 1) << 3) + 4), 0));
            }
        }
    }
    return (void*)(0);
}

}
