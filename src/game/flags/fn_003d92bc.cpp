#include "wkc2.h"

extern "C" {

void* fn_002e4124(u32);
int fn_00320a64(void*);
static int __attribute__((noinline)) stub_003d51fc(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003d56a8(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003d5894(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003d5b20(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003d5da4(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
void* fn_00454564(void*, void*, int);
void* fn_0045511c(void*, void*, int);
void* fn_00455f2c(void*, void*, int);
void* fn_00456ae4(void*, void*, int);
void* fn_004578f4(void*, void*, int);

struct unk_003d92bc_gm128c;
struct unk_003d92bc_gm1294;
struct unk_003d92bc_gm128c_0;
struct unk_003d92bc_gm1294_0;
struct unk_003d92bc_gm1294_0_6c;
struct unk_003d92bc_gm1294_0_6c_8;
struct unk_003d92bc_gm128c {
    unk_003d92bc_gm128c_0* f_0;
};
struct unk_003d92bc_gm1294 {
    unk_003d92bc_gm1294_0* f_0;
};
struct unk_003d92bc_gm128c_0 {
    u32 f_0;
};
struct unk_003d92bc_gm1294_0 {
    char pad_0[108];
    unk_003d92bc_gm1294_0_6c* f_6c;
};
struct unk_003d92bc_gm1294_0_6c {
    char pad_0[8];
    unk_003d92bc_gm1294_0_6c_8* f_8;
};
struct unk_003d92bc_gm1294_0_6c_8 {
    char pad_0[24];
    u32 f_18;
};
extern unk_003d92bc_gm1294 g_003d92bc_0;
extern unk_003d92bc_gm128c g_003d92bc_1;
int fn_003d92bc(void* a0, void* a1) {
    void* t0;
    int t1;
    void* t2;
    int t3;
    void* t4;
    int t5;
    void* t6;
    int t7;
    void* t8;
    int t9;
    void* t10;
    int t11;
    void* t12;
    int t13;
    void* t14;
    int t15;
    void* t16;
    int t17;
    void* t18;
    int t19;
    u32 v0;
    v0 = (u32)((&g_003d92bc_0)->f_0->f_6c->f_8->f_18);
    t0 = fn_002e4124((u32)((&g_003d92bc_1)->f_0->f_0));
    t1 = fn_00320a64((void*)(t0));
    if ((int)((u32)(t1) & 0xff) == (int)(0)) {
        t2 = fn_00455f2c((void*)(v0), (void*)(a1), (int)(0));
        if ((int)(t2) != (int)(0)) {
            t3 = stub_003d5894((void*)(a0), (u16)(FIELD(u16, t2, 8)));
            return (int)((int)(short)(t3));
        }
        t4 = fn_004578f4((void*)(v0), (void*)(a1), (int)(0));
        if ((int)(t4) != (int)(0)) {
            t5 = stub_003d51fc((void*)(a0), (u16)(FIELD(u16, t4, 8)));
            return (int)((int)(short)(t5));
        }
        t6 = fn_00454564((void*)(v0), (void*)(a1), (int)(0));
        if ((int)(t6) != (int)(0)) {
            t7 = stub_003d5da4((void*)(a0), (u16)(FIELD(u16, t6, 8)));
            return (int)((int)(short)(t7));
        }
        t8 = fn_00456ae4((void*)(v0), (void*)(a1), (int)(1));
        if ((int)(t8) != (int)(0)) {
            t9 = stub_003d56a8((void*)(a0), (u16)(FIELD(u16, t8, 8)));
            return (int)((int)(short)(t9));
        }
        return (int)(0);
    }
    t10 = fn_0045511c((void*)(v0), (void*)(a1), (int)(0));
    if ((int)(t10) != (int)(0)) {
        t11 = stub_003d5b20((void*)(a0), (u16)(FIELD(u16, t10, 8)));
        return (int)((int)(short)(t11));
    }
    t12 = fn_00455f2c((void*)(v0), (void*)(a1), (int)(0));
    if ((int)(t12) != (int)(0)) {
        t13 = stub_003d5894((void*)(a0), (u16)(FIELD(u16, t12, 8)));
        return (int)((int)(short)(t13));
    }
    t14 = fn_00454564((void*)(v0), (void*)(a1), (int)(0));
    if ((int)(t14) != (int)(0)) {
        t15 = stub_003d5da4((void*)(a0), (u16)(FIELD(u16, t14, 8)));
        return (int)((int)(short)(t15));
    }
    t16 = fn_004578f4((void*)(v0), (void*)(a1), (int)(0));
    if ((int)(t16) != (int)(0)) {
        t17 = stub_003d51fc((void*)(a0), (u16)(FIELD(u16, t16, 8)));
        return (int)((int)(short)(t17));
    }
    t18 = fn_00456ae4((void*)(v0), (void*)(a1), (int)(1));
    if ((int)(t18) == (int)(0)) {
        return (int)(0);
    }
    t19 = stub_003d56a8((void*)(a0), (u16)(FIELD(u16, t18, 8)));
    return (int)((int)(short)(t19));
}

}
