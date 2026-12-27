// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_008f5b1c(void* p0, u32 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
int fn_00bc8710(void*);
int fn_00bc8780(void*, void*, void*, int, int, int, int, int);
int fn_00bc8890(void*, void*);

struct unk_00900c48_l;
struct unk_00900c48_gm5430;
struct unk_00900c48_gm5590;
struct unk_00900c48_l {
    vec f_0;
    vec f_10;
    void* f_20;
    u32 f_24;
    u32 f_28;
    union { u32 v_u32; void* v_voidp; } f_2c;
    u32 f_30;
    u32 f_34;
    u32 f_38;
    u32 f_3c;
};
struct unk_00900c48_gm5430 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
struct unk_00900c48_gm5590 {
    char pad_0[56];
    u32 f_38;
    u32 f_3c;
};
extern char g_00900c48_0[];
extern unk_00900c48_gm5590 g_00900c48_1;
extern unk_00900c48_gm5430 g_00900c48_2;
void fn_00900c48(void* a0, void* a1) {
    void* t1;
    int t2;
    void* t3;
    unk_00900c48_l l;
    int v0;
    l.f_10 = (vector float){0, 0, 0, 0};
    l.f_0 = (vector float){0, 0, 0, 0};
    fn_00bc8890((void*)((&l)), (void*)(g_00900c48_0));
    t1 = stub_008f5b1c((void*)(a0), (u32)((&g_00900c48_1)->f_3c));
    l.f_2c.v_u32 = (u32)(0);
    l.f_20 = (void*)(t1);
    if ((int)(t1) != (int)(0)) {
        t2 = fn_00bc8710((void*)(t1));
        v0 = (int)(t2);
    } else {
        v0 = (int)(0);
    }
    l.f_24 = (u32)(v0);
    l.f_30 = (u32)((&g_00900c48_2)->f_0);
    l.f_28 = (u32)(2);
    l.f_2c.v_voidp = (void*)((&l));
    l.f_34 = (u32)((&g_00900c48_2)->f_4);
    l.f_38 = (u32)((&g_00900c48_2)->f_8);
    l.f_3c = (u32)((&g_00900c48_2)->f_c);
    t3 = stub_008f5b1c((void*)(a0), (u32)((&g_00900c48_1)->f_38));
    fn_00bc8780((void*)(a1), (void*)(t3), (void*)((&l.f_20)), (int)(0), (int)(0), (int)(123), (int)(125), (int)(58));
}

}
