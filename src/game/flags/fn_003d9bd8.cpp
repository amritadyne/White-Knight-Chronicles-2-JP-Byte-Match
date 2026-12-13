#include "wkc2.h"

extern "C" {

void* fn_002e4124(u32);
int fn_00320a64(void*);
static int __attribute__((noinline)) stub_003d5124(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003d5644(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003d582c(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003d5a84(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_003d5d40(void* p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
void* fn_004547bc(void*, void*, int);
void* fn_00455374(void*, void*, int);
void* fn_00456184(void*, void*, int);
void* fn_00456d3c(void*, void*, int);
void* fn_00457b4c(void*, void*, int);

struct unk_003d9bd8_gm128c;
struct unk_003d9bd8_gm1294;
struct unk_003d9bd8_gm128c_0;
struct unk_003d9bd8_gm1294_0;
struct unk_003d9bd8_gm1294_0_6c;
struct unk_003d9bd8_gm1294_0_6c_8;
struct unk_003d9bd8_gm128c {
    unk_003d9bd8_gm128c_0* f_0;
};
struct unk_003d9bd8_gm1294 {
    unk_003d9bd8_gm1294_0* f_0;
};
struct unk_003d9bd8_gm128c_0 {
    u32 f_0;
};
struct unk_003d9bd8_gm1294_0 {
    char pad_0[108];
    unk_003d9bd8_gm1294_0_6c* f_6c;
};
struct unk_003d9bd8_gm1294_0_6c {
    char pad_0[8];
    unk_003d9bd8_gm1294_0_6c_8* f_8;
};
struct unk_003d9bd8_gm1294_0_6c_8 {
    char pad_0[24];
    u32 f_18;
};
extern unk_003d9bd8_gm1294 g_003d9bd8_0;
extern unk_003d9bd8_gm128c g_003d9bd8_1;
int fn_003d9bd8(void* a0, void* a1) {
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
    v0 = (u32)((&g_003d9bd8_0)->f_0->f_6c->f_8->f_18);
    t0 = fn_002e4124((u32)((&g_003d9bd8_1)->f_0->f_0));
    t1 = fn_00320a64((void*)(t0));
    if ((int)((u32)(t1) & 0xff) == (int)(0)) {
        t2 = fn_00456184((void*)(v0), (void*)(a1), (int)(0));
        if ((int)(t2) != (int)(0)) {
            t3 = stub_003d582c((void*)(a0), (u16)(FIELD(u16, t2, 8)));
            return (int)((int)((u32)(t3) & 0xff));
        }
        t4 = fn_00457b4c((void*)(v0), (void*)(a1), (int)(0));
        if ((int)(t4) != (int)(0)) {
            t5 = stub_003d5124((void*)(a0), (u16)(FIELD(u16, t4, 8)));
            return (int)((int)((u32)(t5) & 0xff));
        }
        t6 = fn_004547bc((void*)(v0), (void*)(a1), (int)(0));
        if ((int)(t6) != (int)(0)) {
            t7 = stub_003d5d40((void*)(a0), (u16)(FIELD(u16, t6, 8)));
            return (int)((int)((u32)(t7) & 0xff));
        }
        t8 = fn_00456d3c((void*)(v0), (void*)(a1), (int)(1));
        if ((int)(t8) != (int)(0)) {
            t9 = stub_003d5644((void*)(a0), (u16)(FIELD(u16, t8, 8)));
            return (int)((int)((u32)(t9) & 0xff));
        }
        return (int)(0);
    }
    t10 = fn_00455374((void*)(v0), (void*)(a1), (int)(0));
    if ((int)(t10) != (int)(0)) {
        t11 = stub_003d5a84((void*)(a0), (u16)(FIELD(u16, t10, 8)));
        return (int)((int)((u32)(t11) & 0xff));
    }
    t12 = fn_00456184((void*)(v0), (void*)(a1), (int)(0));
    if ((int)(t12) != (int)(0)) {
        t13 = stub_003d582c((void*)(a0), (u16)(FIELD(u16, t12, 8)));
        return (int)((int)((u32)(t13) & 0xff));
    }
    t14 = fn_004547bc((void*)(v0), (void*)(a1), (int)(0));
    if ((int)(t14) != (int)(0)) {
        t15 = stub_003d5d40((void*)(a0), (u16)(FIELD(u16, t14, 8)));
        return (int)((int)((u32)(t15) & 0xff));
    }
    t16 = fn_00457b4c((void*)(v0), (void*)(a1), (int)(0));
    if ((int)(t16) != (int)(0)) {
        t17 = stub_003d5124((void*)(a0), (u16)(FIELD(u16, t16, 8)));
        return (int)((int)((u32)(t17) & 0xff));
    }
    t18 = fn_00456d3c((void*)(v0), (void*)(a1), (int)(1));
    if ((int)(t18) == (int)(0)) {
        return (int)(0);
    }
    t19 = stub_003d5644((void*)(a0), (u16)(FIELD(u16, t18, 8)));
    return (int)((int)((u32)(t19) & 0xff));
}

}
