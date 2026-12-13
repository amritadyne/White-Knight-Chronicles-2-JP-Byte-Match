#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_005594e0(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
void* fn_00570844(u32, void*);
void* fn_005a635c(void*);

struct unk_00559628_a0 {
    char pad_0[4];
    u32 f_4;
    u16 f_8;
};
void* fn_00559628(unk_00559628_a0* a0) {
    void* t0;
    int t1;
    void* t2;
    t0 = fn_00570844((u32)(a0->f_4), (void*)((int)(short)(a0->f_8)));
    if ((int)(t0) != (int)(0)) {
        return (void*)(t0);
    }
    t1 = stub_005594e0((void*)(a0));
    if ((int)((u32)(t1) & 0xff) == (int)(0)) {
        return (void*)(t0);
    }
    t2 = fn_005a635c((void*)(a0));
    return (void*)(t2);
}

}
