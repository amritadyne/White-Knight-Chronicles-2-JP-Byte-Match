#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00467e7c(int p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static void* __attribute__((noinline)) stub_00468034(int p0, void* p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static void* __attribute__((noinline)) stub_004681e4(int p0, void* p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static void* __attribute__((noinline)) stub_004683e8(int p0, void* p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static void* __attribute__((noinline)) stub_00468910(int p0, void* p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static void* __attribute__((noinline)) stub_00468b64(int p0, void* p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }

void* fn_00468e8c(int a0, void* a1) {
    void* t0;
    void* t1;
    void* t2;
    void* t3;
    void* t4;
    int t5;
    t0 = stub_00468b64((int)(a0), (void*)(a1), (int)(0));
    if ((int)(t0) != (int)(0)) {
        return (void*)(t0);
    }
    t1 = stub_00468910((int)(a0), (void*)(a1), (int)(0));
    if ((int)(t1) != (int)(0)) {
        return (void*)(t1);
    }
    t2 = stub_004683e8((int)(a0), (void*)(a1), (int)(0));
    if ((int)(t2) != (int)(0)) {
        return (void*)(t2);
    }
    if ((int)(a1) == (int)(0)) {
        return (void*)(0);
    }
    t3 = stub_004681e4((int)(a0), (void*)(a1), (int)(0));
    if ((int)(t3) != (int)(0)) {
        return (void*)(t3);
    }
    t4 = stub_00468034((int)(a0), (void*)(a1), (int)(0));
    if ((int)(t4) != (int)(0)) {
        return (void*)(t4);
    }
    t5 = stub_00467e7c((int)(a0), (void*)(a1), (int)(0));
    return (void*)(t5);
}

}
