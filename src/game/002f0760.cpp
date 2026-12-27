#include "wkc2.h"
extern "C" {
static int __attribute__((noinline)) stub_002e4124(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void __attribute__((noinline)) stub_002ea504(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002ea5b4(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002ea740(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002ea778(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002ea7f0(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002ea828(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002ea8e0(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002ea998(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eaa24(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eaa88(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eaaec(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eab8c(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eac44(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002ead20(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eafec(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb088(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb100(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb178(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb22c(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb2b8(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb31c(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb448(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb4d4(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb664(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb75c(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002eb950(int p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_002f00e4(void* p0, int p1, int p2, int p3, int p4, int p5) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); }
struct unk_002f0760_a0 {
    char pad_0[276];
    u16 f_114;
    char pad_116[52];
    u16 f_14a;
    char pad_14c[36];
    u32 f_170;
};
extern "C" int fn_002f0760(unk_002f0760_a0* a0) {
    int t0;
    a0->f_114 = (u16)(309);
    a0->f_14a = (u16)(3800);
    t0 = stub_002e4124((void*)(a0));
    a0->f_170 = (u32)(t0);
    stub_002eb75c((int)(2));
    stub_002eb664((int)(2));
    stub_002eb4d4((int)(2));
    stub_002eb448((int)(2));
    stub_002eb31c((int)(2));
    stub_002eb2b8((int)(2));
    stub_002eb22c((int)(2));
    stub_002eb178((int)(2));
    stub_002eb100((int)(2));
    stub_002eb088((int)(2));
    stub_002ea8e0((int)(3));
    stub_002ea828((int)(3));
    stub_002ea778((int)(3));
    stub_002ead20((int)(2));
    stub_002eac44((int)(0));
    stub_002eab8c((int)(0));
    stub_002eaaec((int)(3));
    stub_002eaa88((int)(1));
    stub_002eaa24((int)(0));
    stub_002ea998((int)(0));
    stub_002ea7f0((int)(2));
    stub_002ea740((int)(2));
    stub_002eb950((int)(2));
    stub_002eafec((int)(0));
    stub_002ea5b4((int)(0));
    stub_002ea504((int)(0));
    stub_002f00e4((void*)(a0), (int)(1008), (int)(0), (int)(0), (int)(5), (int)(0));
    return (int)(1);
}
}
