// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_000769b4(void*, void*, int, int, int, int);
int fn_0007a2cc(void*, void*, void*, int, int, int, int, int);
static void* __attribute__((noinline)) stub_006ae4f0(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
int fn_00bc2f00(void*);
int fn_00bc3120(void*, void*, u16);

struct unk_006bf7e4_l;
struct unk_006bf7e4_g4568;
struct unk_006bf7e4_l {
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
struct unk_006bf7e4_g4568 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
extern char g_006bf7e4_0[];
extern char g_006bf7e4_1[];
extern char g_006bf7e4_2[];
extern unk_006bf7e4_g4568 g_006bf7e4_3;
void fn_006bf7e4(void* a0, void* a1, void* a2, int a3) {
    void* t0;
    void* t2;
    int t3;
    void* t4;
    unk_006bf7e4_l l;
    int v0;
    t0 = fn_000769b4((void*)(g_006bf7e4_0), (void*)(g_006bf7e4_1), (int)(0), (int)(-1), (int)(0), (int)(0));
    l.f_10 = (vector float){0, 0, 0, 0};
    l.f_0 = (vector float){0, 0, 0, 0};
    fn_00bc3120((void*)((&l)), (void*)(g_006bf7e4_2), (u16)((u16)a3));
    t2 = stub_006ae4f0((void*)(a0), (void*)(t0));
    l.f_2c.v_u32 = (u32)(0);
    l.f_20 = (void*)(t2);
    if ((int)(t2) != (int)(0)) {
        t3 = fn_00bc2f00((void*)(t2));
        v0 = (int)(t3);
    } else {
        v0 = (int)(0);
    }
    l.f_24 = (u32)(v0);
    l.f_30 = (u32)((&g_006bf7e4_3)->f_0);
    l.f_28 = (u32)(2);
    l.f_2c.v_voidp = (void*)((&l));
    l.f_34 = (u32)((&g_006bf7e4_3)->f_4);
    l.f_38 = (u32)((&g_006bf7e4_3)->f_8);
    l.f_3c = (u32)((&g_006bf7e4_3)->f_c);
    t4 = stub_006ae4f0((void*)(a0), (void*)(a2));
    fn_0007a2cc((void*)(a1), (void*)(t4), (void*)((&l.f_20)), (int)(0), (int)(0), (int)(123), (int)(125), (int)(58));
}

}
