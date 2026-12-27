// flags -O2
#include "wkc2.h"

extern "C" {

int fn_000c09dc_2(int, int, int, int, int, int, void*);
int fn_000c09dc(int, int, int, int, int, int);
static int __attribute__((noinline)) stub_000f92bc(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static int __attribute__((noinline)) stub_000f92ec(void) { int r; __asm__ volatile ("" : "=r"(r)); return r; }
static int __attribute__((noinline)) stub_000f93b4(u32 p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void* __attribute__((noinline)) stub_000f9420(int p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_000fc75c(int p0, int p1, int p2, int p3, int p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }
int fn_0012785c(u32);
int fn_00129508(u32);
int fn_003df774(void*, void*);

struct unk_001036dc_gm69ac;
struct unk_001036dc_gm69ac_0;
struct unk_001036dc_gm69ac_0_6c;
struct unk_001036dc_gm69ac_0_90;
struct unk_001036dc_gm69ac_0_6c_8;
struct unk_001036dc_gm69ac {
    unk_001036dc_gm69ac_0* f_0;
};
struct unk_001036dc_gm69ac_0 {
    char pad_0[108];
    unk_001036dc_gm69ac_0_6c* f_6c;
    char pad_70[20];
    u32 f_84;
    char pad_88[8];
    unk_001036dc_gm69ac_0_90* f_90;
};
struct unk_001036dc_gm69ac_0_6c {
    char pad_0[8];
    unk_001036dc_gm69ac_0_6c_8* f_8;
};
struct unk_001036dc_gm69ac_0_90 {
    char pad_0[444];
    u8 f_1bc;
    u8 f_1bd;
};
struct unk_001036dc_gm69ac_0_6c_8 {
    char pad_0[264];
    u32 f_108;
};
extern unk_001036dc_gm69ac g_001036dc_0;
extern char g_001036dc_1[];
int fn_001036dc(int a0) {
    int t0;
    int t1;
    int t2;
    int t3;
    int t4;
    int t5;
    int t6;
    int t7;
    int t8;
    int t9;
    int t10;
    int t11;
    int t12;
    int t13;
    int t14;
    int t15;
    int t16;
    int t17;
    int t18;
    int t19;
    u32 v0;
    unk_001036dc_gm69ac_0_90* v2;
    t0 = (int)stub_000f9420((int)(a0), (int)(31));
    if ((int)(t0) != (int)(0)) {
        t1 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
        return (int)(t1);
    }
    t2 = stub_000f92bc();
    if ((int)((u32)(t2) & 0xff) != (int)(0)) {
        t3 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
        return (int)(t3);
    }
    t4 = stub_000f93b4((u32)((u32)(t2) & 0xff));
    if ((int)((u32)(t4) & 0xff) != (int)(0)) {
        t5 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
        return (int)(t5);
    }
    v0 = (u32)((&g_001036dc_0)->f_0->f_84);
    t6 = fn_00129508((u32)(v0));
    if ((int)(t6) != (int)(0)) {
        t7 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
        return (int)(t7);
    }
    t8 = fn_0012785c((u32)(v0));
    if ((int)(t8) != (int)(0)) {
        t9 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
        return (int)(t9);
    }
    t10 = stub_000f92ec();
    if ((int)((u32)(t10) & 0xff) != (int)(0)) {
        t11 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
        return (int)(t11);
    }
    if ((int)((&g_001036dc_0)->f_0->f_6c) == (int)(0)) {
        t12 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
        return (int)(t12);
    }
    if ((int)((&g_001036dc_0)->f_0->f_6c->f_8) == (int)(0)) {
        t13 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
        return (int)(t13);
    }
    if ((int)((&g_001036dc_0)->f_0->f_6c->f_8->f_108) == (int)(0)) {
        t14 = fn_000c09dc_2((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5), (void*)((&g_001036dc_0)->f_0->f_6c->f_8));
        return (int)(t14);
    }
    v2 = (unk_001036dc_gm69ac_0_90*)((&g_001036dc_0)->f_0->f_90);
    t15 = fn_003df774((void*)((&g_001036dc_0)->f_0->f_6c->f_8->f_108), (void*)(g_001036dc_1));
    if ((int)((u32)(t15) & 0xff) == (int)(0)) {
        t16 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
        return (int)(t16);
    }
    if ((int)(v2->f_1bc) != (int)(v2->f_1bd)) {
        t17 = fn_000c09dc_2((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5), (void*)(v2));
        return (int)(t17);
    }
    t18 = stub_000fc75c((int)(a0), (int)(2), (int)(2), (int)(30054), (int)(0));
    if ((int)((u32)(t18) & 0xff) != (int)(0)) {
        return (int)((u32)(t18) & 0xff);
    }
    t19 = fn_000c09dc((int)(a0), (int)(2), (int)(30054), (int)(0), (int)(0), (int)(5));
    return (int)(t19);
}

}
