#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0059a41c(int p0, u16 p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static float __attribute__((noinline)) stub_0059be50(int p0) { float r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static float __attribute__((noinline)) stub_0059cac0(int p0) { float r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static float __attribute__((noinline)) stub_0059cb60(int p0) { float r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_0059cdcc(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_0059cf30(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_0059d31c(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static u32 __attribute__((noinline)) stub_0059d498(int p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_0059d5a4_a0_0;
struct unk_0059d5a4_a0_c;
struct unk_0059d5a4_a0_10;
struct unk_0059d5a4_a0_4;
struct unk_0059d5a4_a0_8;
struct unk_0059d5a4_a0_0 {
    char pad_0[80];
    float f_50;
};
struct unk_0059d5a4_a0_c {
    char pad_0[40];
    float f_28;
};
struct unk_0059d5a4_a0_10 {
    u16 f_0;
};
struct unk_0059d5a4_a0_4 {
    char pad_0[48];
    float f_30;
    float f_34;
    char pad_38[24];
    float f_50;
};
struct unk_0059d5a4_a0_8 {
    char pad_0[40];
    float f_28;
};
struct unk_0059d5a4_a0 {
    unk_0059d5a4_a0_0* f_0;
    unk_0059d5a4_a0_4* f_4;
    unk_0059d5a4_a0_8* f_8;
    unk_0059d5a4_a0_c* f_c;
    unk_0059d5a4_a0_10* f_10;
};
void fn_0059d5a4(unk_0059d5a4_a0* a0, int a1, int a2) {
    int t0;
    int t1;
    int t2;
    int t3;
    int t4;
    float t5;
    float t6;
    float t7;
    unk_0059d5a4_a0_8* v0;
    unk_0059d5a4_a0_0* v1;
    unk_0059d5a4_a0_c* v2;
    unk_0059d5a4_a0_4* v3;
    float v4;
    float v5, v6;
    float v7;
    v1 = (unk_0059d5a4_a0_0*)(a0->f_0);
    v3 = (unk_0059d5a4_a0_4*)(a0->f_4);
    v0 = (unk_0059d5a4_a0_8*)(a0->f_8);
    v2 = (unk_0059d5a4_a0_c*)(a0->f_c);
    t0 = stub_0059a41c((int)(a2), (u16)(a0->f_10->f_0));
    if ((int)((u32)(t0) & 0xff) != (int)(0)) {
        v4 = (float)(v3->f_50);
        t1 = stub_0059d498((int)(a2), (int)((int)(v1->f_50)));
        v3->f_50 = v4 + (float)(int)(t1);
        t2 = stub_0059d31c((u32)(a2), (u32)((int)(v1->f_50)));
        v3->f_50 = (v4 + (float)(int)(t1)) - (float)(int)(t2);
        v5 = (float)(v2->f_28);
        t3 = stub_0059cf30((int)(a2), (int)((int)(v0->f_28)));
        v2->f_28 = v5 + (float)(t3);
        t4 = stub_0059cdcc((u32)(a2), (int)((int)(v0->f_28)));
        v2->f_28 = (v5 + (float)(int)(t3)) - (float)(int)(t4);
        v6 = (float)(v3->f_30);
        t5 = stub_0059cb60((int)(a2));
        v3->f_30 = v6 + t5;
        t6 = stub_0059cac0((int)(a2));
        v3->f_30 = (v6 + t5) - t6;
        v7 = (float)(v3->f_34);
        t7 = stub_0059be50((int)(a2));
        v3->f_34 = t7 + v7;
    }
}

}
