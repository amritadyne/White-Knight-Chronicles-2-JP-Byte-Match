#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a3f444(int p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
int fn_00a413ac(int, int);
void fn_00a4163c(int, void*);

struct unk_00a3f560_a1 {
    char pad_0[164];
    u8 f_a4;
};
void* fn_00a3f560(int a0, unk_00a3f560_a1* a1) {
    void* t0;
    int t2;
    t0 = stub_00a3f444((int)(a0), (void*)(a1));
    if ((int)(t0) == (int)(0)) {
        fn_00a4163c((int)(a0), (void*)((&a1->f_a4)));
        t2 = fn_00a413ac((int)(a0), (int)(8));
    }
    return (void*)(t0);
}

}
