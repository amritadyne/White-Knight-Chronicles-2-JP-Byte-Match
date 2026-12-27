// flags -O2
#include "wkc2.h"

extern "C" {

bool fn_003ac5c4(void*, int);
static int __attribute__((noinline)) stub_003fa870(int p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void* __attribute__((noinline)) stub_003fa8b8(int p0, u16 p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static void* __attribute__((noinline)) stub_003fbb30(int p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

int fn_003fbbe4(int a0) {
    int t0;
    void* t1;
    void* t2;
    int t3;
    int v0;
    int v11;
    int v12;
    int v15;
    int v16;
    t0 = stub_003fa870((int)(a0));
    if ((int)((u32)(t0) & 0xffff) != (int)(0)) {
        v11 = (int)(0);
        v12 = (int)(0);
        do {
            t1 = stub_003fa8b8((int)(a0), (u16)((u16)v12));
            t2 = stub_003fbb30((int)(a0), (void*)(t1));
            if ((int)(t2) != (int)(0)) {
                t3 = fn_003ac5c4((void*)(t2), (int)(0));
                v15 = (int)((int)((u32)(-(int)(__builtin_abs((int)(t3)))) >> 31) + (int)(v11));
            } else {
                v15 = (int)(v11);
            }
            v0 = (int)((u32)(v12 + 1) & 0xffff);
            v11 = (int)(v15);
            v12 = (int)(v12 + 1);
        } while ((int)((u32)(t0) & 0xffff) != (int)(v0));
        v16 = (int)((u32)(v11) & 0xffff);
    } else {
        v16 = (int)(0);
    }
    return (int)(v16);
}

}
