// flags -O2
#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_00a7d0ec(void) { __asm__ volatile (""); }
static int __attribute__((noinline)) stub_00a7fc2c(void* p0, void* p1, int p2, int p3) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }
int fn_00aa5bb0(void*, void*, void*, int);
void* fn_00aa6780(int, int);
void fn_00bc80a0(void*, int, int);

struct unk_00a7fe54_l;
struct unk_00a7fe54_gm1b04;
struct unk_00a7fe54_l {
    u32 f_0;
};
struct unk_00a7fe54_gm1b04 {
    u32 f_0;
    void* f_4;
    void* f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
    u32 f_1c;
    u32 f_20;
    char pad_24[44];
    u32 f_50;
    char pad_54[44];
    u32 f_80;
    char pad_84[52];
    u32 f_b8;
    u8 f_bc;
};
extern unk_00a7fe54_gm1b04 g_00a7fe54_0;
extern char g_00a7fe54_1[];
extern char g_00a7fe54_2[];
extern char g_00a7fe54_3[];
extern char g_00a7fe54_4[];
extern char g_00a7fe54_5[];
int fn_00a7fe54(void* a0) {
    int t4;
    int t5;
    int t6;
    unk_00a7fe54_l l;
    u32 v0;
    if ((int)((&g_00a7fe54_0)->f_0) != (int)(0)) {
        return (int)(0);
    }
    v0 = (u32)((&g_00a7fe54_0)->f_0);
    fn_00bc80a0((void*)((&g_00a7fe54_0)), (int)(0), (int)(212));
    fn_00aa5bb0((void*)(a0), (void*)(g_00a7fe54_1), (void*)((&(&g_00a7fe54_0)->f_18)), (int)(32));
    fn_00aa5bb0((void*)(a0), (void*)(g_00a7fe54_2), (void*)((&(&g_00a7fe54_0)->f_bc)), (int)(0));
    fn_00aa5bb0((void*)(a0), (void*)(g_00a7fe54_3), (void*)((&l)), (int)(16384));
    (&g_00a7fe54_0)->f_8 = (void*)((&(&g_00a7fe54_0)->f_4));
    (&g_00a7fe54_0)->f_c = (u32)(-1);
    (&g_00a7fe54_0)->f_10 = (u32)(v0);
    (&g_00a7fe54_0)->f_0 = (u32)(1);
    (&g_00a7fe54_0)->f_20 = (u32)(-1);
    (&g_00a7fe54_0)->f_50 = (u32)(-1);
    (&g_00a7fe54_0)->f_80 = (u32)(-1);
    (&g_00a7fe54_0)->f_4 = (void*)((&(&g_00a7fe54_0)->f_4));
    t4 = (int)fn_00aa6780((int)((int)l.f_0), (int)(0));
    (&g_00a7fe54_0)->f_b8 = (u32)(t4);
    if ((int)(t4) != (int)(0)) {
        t5 = (int)fn_00aa6780((int)((int)((u32)((&g_00a7fe54_0)->f_18) << 2)), (int)(1));
        (&g_00a7fe54_0)->f_14 = (u32)(t5);
        if ((int)(t5) != (int)(0)) {
            t6 = stub_00a7fc2c((void*)(g_00a7fe54_5), (void*)(g_00a7fe54_4), (int)(0), (int)(0));
            (&g_00a7fe54_0)->f_1c = (u32)(t6);
            return (int)(1);
        }
    }
    stub_00a7d0ec();
    return (int)(0);
}

}
