#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_0004bc20(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static void* __attribute__((noinline)) stub_0004c184(int p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static void* __attribute__((noinline)) stub_00057c30(int p0, void* p1, void* p2, void* p3, u32 p4, int p5) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5)); return r; }
static void __attribute__((noinline)) stub_00059608(int p0, void* p1, void* p2, int p3) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); }

void* fn_0005a31c(int a0, int a1, void* a2, void* a3, u32 a4) {
    void* t0;
    void* t1;
    void* t2;
    void* t3;
    t0 = stub_0004c184((int)(a0), (int)(a1));
    if ((int)(t0) != (int)(0)) {
        t1 = stub_0004bc20((void*)(t0), (void*)(a2));
        if ((int)(t1) != (int)(0)) {
            t2 = stub_0004bc20((void*)(t0), (void*)(a3));
            if ((int)(t2) != (int)(0)) {
                t3 = stub_00057c30((int)(a0), (void*)(t0), (void*)(t1), (void*)(t2), (u32)(FIELD(u32, t2, 60)), (int)((int)a4));
                stub_00059608((int)(a0), (void*)(t1), (void*)(t3), (int)((int)FIELD(u32, t1, 52)));
                return (void*)(FIELD(u32, t3, 48));
            }
        }
    }
    return (void*)(0);
}

}
