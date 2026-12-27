// flags -O2
#include "wkc2.h"

extern "C" {

static bool __attribute__((noinline)) stub_00a0f27c_2(void* p0) { bool r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00a0f27c(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
void* fn_00a13908(int, int);
void* fn_00a13cc0(int, int);

struct unk_00a0f4d4_gm2c40;
struct unk_00a0f4d4_gm2c40_0;
struct unk_00a0f4d4_gm2c40 {
    unk_00a0f4d4_gm2c40_0* f_0;
};
struct unk_00a0f4d4_gm2c40_0 {
    char pad_0[248];
    u32 f_f8;
};
extern unk_00a0f4d4_gm2c40 g_00a0f4d4_0;
void* fn_00a0f4d4(int a0, int a1) {
    void* t0;
    int t1;
    void* t2;
    int t3;
    t0 = fn_00a13908((int)(a0), (int)(a1));
    if ((int)(t0) != (int)(0)) {
        FIELD(u32, t0, 4) = (u32)((&g_00a0f4d4_0)->f_0->f_f8);
        t1 = stub_00a0f27c((void*)(t0), (int)(a1));
        return (void*)(t1);
    }
    t2 = fn_00a13cc0((int)(a0), (int)(a1));
    if ((int)(t2) != (int)(0)) {
        FIELD(u32, t2, 4) = (u32)((&g_00a0f4d4_0)->f_0->f_f8);
        t3 = stub_00a0f27c_2((void*)(t2));
        return (void*)(t3);
    }
    return (void*)(t2);
}

}
