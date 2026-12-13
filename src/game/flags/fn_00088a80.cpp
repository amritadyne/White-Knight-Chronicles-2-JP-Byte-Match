#include "wkc2.h"

extern "C" {

int fn_0007c3d0(void*, int, void*, int);
void* fn_0007c62c(int, int);
static void* __attribute__((noinline)) stub_000888b8(void* p0, void* p1, void* p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

void* fn_00088a80(void* a0, int a1, void* a2) {
    void* t0;
    void* t1;
    int t2;
    t0 = fn_0007c62c((int)(a1), (int)(1));
    t1 = stub_000888b8((void*)(a0), (void*)(t0), (void*)(a2));
    if ((int)(t1) != (int)(0)) {
        t2 = fn_0007c3d0((void*)(t1), (int)(a1), (void*)(-1), (int)(0));
    }
    return (void*)(t1);
}

}
