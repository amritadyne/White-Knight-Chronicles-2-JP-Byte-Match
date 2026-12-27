// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_008f5b1c(void* p0, u32 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
int fn_00bc8710(void*);
int fn_00bc8780(void*, void*, void*, int, int, int, int, int);
int fn_00bc8890(void*, void*, int);

struct unk_00900e78_l;
struct unk_00900e78_gm5430;
struct unk_00900e78_gm5590;
struct unk_00900e78_l {
    void* f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    void* f_10;
    u32 f_14;
    u32 f_18;
    union { u32 v_u32; void* v_voidp; } f_1c;
    u32 f_20;
    u32 f_24;
    u32 f_28;
    u32 f_2c;
    vec f_30;
    vec f_40;
    vec f_50;
    vec f_60;
};
struct unk_00900e78_gm5430 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
struct unk_00900e78_gm5590 {
    char pad_0[40];
    u32 f_28;
    char pad_2c[4];
    u32 f_30;
    u32 f_34;
};
extern char g_00900e78_0[];
extern unk_00900e78_gm5590 g_00900e78_1;
extern unk_00900e78_gm5430 g_00900e78_2;
void fn_00900e78(void* a0, void* a1, int a2, int a3) {
    void* t1;
    int t2;
    void* t3;
    int t4;
    void* t5;
    unk_00900e78_l l;
    int v0;
    int v2;
    l.f_60 = (vector float){0, 0, 0, 0};
    l.f_30 = (vector float){0, 0, 0, 0};
    l.f_40 = (vector float){0, 0, 0, 0};
    l.f_50 = (vector float){0, 0, 0, 0};
    fn_00bc8890((void*)((&l.f_30)), (void*)(g_00900e78_0), (int)(a3));
    t1 = stub_008f5b1c((void*)(a0), (u32)((&g_00900e78_1)->f_30));
    l.f_c = (u32)(0);
    l.f_0 = (void*)(t1);
    if ((int)(t1) != (int)(0)) {
        t2 = fn_00bc8710((void*)(t1));
        v0 = (int)(t2);
    } else {
        v0 = (int)(0);
    }
    l.f_4 = (u32)(v0);
    l.f_c = (u32)(a2);
    l.f_8 = (u32)(2);
    t3 = stub_008f5b1c((void*)(a0), (u32)((&g_00900e78_1)->f_34));
    l.f_1c.v_u32 = (u32)(0);
    l.f_10 = (void*)(t3);
    if ((int)(t3) != (int)(0)) {
        t4 = fn_00bc8710((void*)(t3));
        v2 = (int)(t4);
    } else {
        v2 = (int)(0);
    }
    l.f_14 = (u32)(v2);
    l.f_20 = (u32)((&g_00900e78_2)->f_0);
    l.f_18 = (u32)(2);
    l.f_1c.v_voidp = (void*)((&l.f_30));
    l.f_24 = (u32)((&g_00900e78_2)->f_4);
    l.f_28 = (u32)((&g_00900e78_2)->f_8);
    l.f_2c = (u32)((&g_00900e78_2)->f_c);
    t5 = stub_008f5b1c((void*)(a0), (u32)((&g_00900e78_1)->f_28));
    fn_00bc8780((void*)(a1), (void*)(t5), (void*)((&l)), (int)(0), (int)(0), (int)(123), (int)(125), (int)(58));
}

}
