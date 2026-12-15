#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00039b00(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00039ba4(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00039c38(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00039ce0(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00039d80(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00039e24(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00039fe8(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static void __attribute__((noinline)) stub_0003a040(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_0003a08c(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_0003a0e0(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_0003a104(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_0003a14c(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

struct unk_0003b890_a0 {
    u8 f_0;
};
extern char g_0003b890_0[];
void* fn_0003b890(unk_0003b890_a0* a0) {
    int t0;
    int t1;
    int t2;
    int t4;
    int t6;
    int t8;
    int t10;
    int t12;
    switch (a0->f_0) {
    case 0:
        t0 = stub_00039b00((void*)(a0));
        t1 = stub_00039fe8((void*)(a0), (int)((int)(~((u32)((int)(signed char)(t0)) | (u32)((int)(signed char)(t0))))));
        break;
    case 6:
        t2 = stub_00039d80((void*)(a0));
        stub_0003a104((void*)(a0), (int)((int)(~((u32)(t2) | (u32)(t2)))));
        return (void*)(a0);
        break;
    case 5:
        t4 = stub_00039e24((void*)(a0));
        stub_0003a14c((void*)(a0), (void*)(~((u32)(t4) | (u32)(t4))));
        return (void*)(a0);
        break;
    case 4:
        t6 = stub_00039d80((void*)(a0));
        stub_0003a104((void*)(a0), (int)((int)(~((u32)(t6) | (u32)(t6)))));
        return (void*)(a0);
        break;
    case 3:
        t8 = stub_00039ce0((void*)(a0));
        stub_0003a0e0((void*)(a0), (int)((int)(~((u32)((u32)(t8) & 0xffff) | (u32)((u32)(t8) & 0xffff)))));
        return (void*)(a0);
        break;
    case 2:
        t10 = stub_00039c38((void*)(a0));
        stub_0003a08c((void*)(a0), (int)((int)(~((u32)((int)(short)(t10)) | (u32)((int)(short)(t10))))));
        return (void*)(a0);
        break;
    case 1:
        t12 = stub_00039ba4((void*)(a0));
        stub_0003a040((void*)(a0), (int)((int)(~((u32)((u32)(t12) & 0xff) | (u32)((u32)(t12) & 0xff)))));
        return (void*)(a0);
        break;
    default:
        break;
    }
    return (void*)(a0);
}

}
