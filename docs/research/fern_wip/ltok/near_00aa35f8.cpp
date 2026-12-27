// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00a843c4(int, void*);
int fn_00a86f7c(int, void*);
static void __attribute__((noinline)) stub_00aa3594(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
void fn_00aa5d44(u32, void*, int, void*, int);

struct unk_00aa35f8_l;
struct unk_00aa35f8_gm11dc;
struct unk_00aa35f8_gm11e0;
struct unk_00aa35f8_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
    u32 f_1c;
    u32 f_20;
    u32 f_24;
    u32 f_28;
    u32 f_2c;
    u32 f_30;
};
struct unk_00aa35f8_gm11dc {
    u32 f_0;
};
struct unk_00aa35f8_gm11e0 {
    u32 f_0;
};
struct unk_00aa35f8_a0 {
    char pad_0[8];
    u32 f_8;
    char pad_c[8];
    u32 f_14;
    u32 f_18;
    char pad_1c[6];
    u16 f_22;
    char pad_24[268];
    u32 f_130;
};
extern unk_00aa35f8_gm11e0 g_00aa35f8_0;
extern unk_00aa35f8_gm11dc g_00aa35f8_1;
extern char g_00aa35f8_2[];
extern char g_00aa35f8_3[];
int fn_00aa35f8(unk_00aa35f8_a0* a0) {
    int t0;
    unk_00aa35f8_l l;
    a0->f_130 = (u32)(-1);
    if ((int)((int)(short)(a0->f_22)) >= (int)(0)) {
        t0 = fn_00a86f7c((int)(0), (void*)(a0));
        if ((int)(t0) >= (int)(0)) {
            stub_00aa3594((void*)(a0), (int)(t0));
            l.f_0 = (u32)(2);
            l.f_20 = (u32)(4096);
            l.f_24 = (u32)(-1);
            l.f_8 = (u32)((int)(a0->f_14) >> 16);
            l.f_c = (u32)((u32)(a0->f_14) & 0xffff);
            l.f_10 = (u32)(a0->f_18);
            l.f_1c = (u32)((int)(short)(a0->f_22));
            l.f_30 = (u32)(0);
            l.f_4 = (u32)(0);
            l.f_14 = (u32)(0);
            l.f_18 = (u32)(0);
            l.f_28 = (u32)(0);
            l.f_2c = (u32)(0);
            fn_00a843c4((int)(t0), (void*)((&l)));
            a0->f_130 = (u32)(t0);
            return (int)(1);
        }
    } else {
        if ((int)((u32)((&g_00aa35f8_0)->f_0) & 0x1) == (int)(0)) {
            return (int)(0);
        }
        fn_00aa5d44((u32)((&g_00aa35f8_1)->f_0), (void*)(g_00aa35f8_3), (int)(115), (void*)(g_00aa35f8_2), (int)((int)a0->f_8));
        return (int)(0);
    }
    return (int)(0);
}

}
