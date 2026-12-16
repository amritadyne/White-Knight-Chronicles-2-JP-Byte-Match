#include "wkc2.h"

extern "C" {

static void __attribute__((noinline)) stub_0012be90(u32 p0, u32 p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_0012d6a4(u32 p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_0012d7c0(u32 p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_0012d8a0(u32 p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_0012da5c(u32 p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_0012dc34(u32 p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static int __attribute__((noinline)) stub_0012def0(u32 p0, u32 p1, u32 p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static void __attribute__((noinline)) stub_0012e40c(u32 p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_0012e908(u32 p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_0012ee28(u32 p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_00130254(u32 p0, u32 p1, u32 p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }

struct unk_001305a0_a0 {
    char pad_0[268];
    u32 f_10c;
};
struct unk_001305a0_a1 {
    char pad_0[4];
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
extern char g_001305a0_0[];
int fn_001305a0(unk_001305a0_a0* a0, unk_001305a0_a1* a1) {
    int t0;
    switch (a1->f_4 + -30001) {
    case 10:
        t0 = stub_0012def0((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        break;
    case 0:
        stub_0012ee28((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        return (int)(0);
        break;
    case 1:
        stub_0012e908((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        return (int)(0);
        break;
    case 2:
        stub_0012e40c((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        return (int)(0);
        break;
    case 3:
        stub_0012be90((u32)(a0->f_10c), (u32)(a1->f_8));
        return (int)(0);
        break;
    case 4:
        stub_0012dc34((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        return (int)(0);
        break;
    case 5:
        stub_0012d7c0((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        return (int)(0);
        break;
    case 6:
        stub_00130254((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        return (int)(0);
        break;
    case 7:
        stub_0012d6a4((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        return (int)(0);
        break;
    case 8:
        stub_0012da5c((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        return (int)(0);
        break;
    case 9:
        stub_0012d8a0((u32)(a0->f_10c), (u32)(a1->f_8), (u32)(a1->f_c));
        return (int)(0);
        break;
    default:
        break;
    }
    return (int)(0);
}

}
