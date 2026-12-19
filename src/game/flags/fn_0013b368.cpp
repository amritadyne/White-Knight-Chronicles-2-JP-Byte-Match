#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_0013ab44(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_0013b090(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_0013b1e4(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
void fn_00bc2ee0(void*, void*, int);

struct unk_0013b368_a0_0;
struct unk_0013b368_a0_0 {
    u32 f_0;
};
struct unk_0013b368_a0 {
    unk_0013b368_a0_0* f_0;
    u32 f_4;
    char pad_8[8];
    u32 f_10;
};
int fn_0013b368(unk_0013b368_a0* a0, void* a1, int a2) {
    int t0;
    int t2;
    int t3;
    int v0;
    t0 = stub_0013b1e4((void*)(a0), (int)(a2));
    if ((int)((u32)(t0) & 0xff) == (int)(0)) {
        a0->f_10 = (u32)(a2);
        return (int)(254);
    }
    if ((int)(a0->f_0) != (int)(0)) {
        v0 = (int)(a0->f_0->f_0);
    } else {
        v0 = (int)(0);
    }
    fn_00bc2ee0((void*)(v0), (void*)(a1), (int)(a2));
    t2 = stub_0013b090((void*)(a0));
    if ((int)((u32)(t2) & 0xff) == (int)(0)) {
        return (int)(0);
    }
    if ((int)((u32)(t2) & 0xff) != (int)(254)) {
        t3 = stub_0013ab44((void*)(a0));
        a0->f_4 = (u32)(0);
    }
    return (int)((int)((u32)(t2) & 0xff));
}

}
