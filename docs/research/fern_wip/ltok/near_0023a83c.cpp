// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_001684d8(u32, void*, void*, void*, void*);
int fn_00189ed4(void*);
static int __attribute__((noinline)) stub_00238ffc(void* p0, u16 p1, void* p2, void* p3, void* p4) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4)); return r; }

struct unk_0023a83c_gm4178;
struct unk_0023a83c_gm4178_0;
struct unk_0023a83c_gm4178 {
    unk_0023a83c_gm4178_0* f_0;
};
struct unk_0023a83c_gm4178_0 {
    char pad_0[4];
    u32 f_4;
};
struct unk_0023a83c_a2 {
    u32 f_0;
};
struct unk_0023a83c_a3 {
    u32 f_0;
};
extern unk_0023a83c_gm4178 g_0023a83c_0;
int fn_0023a83c(void* a0, void* a1, unk_0023a83c_a2* a2, unk_0023a83c_a3* a3, void* a4) {
    int t0;
    int t1;
    int t2;
    if ((int)(a1) == (int)(0)) {
        return (int)(0);
    }
    t0 = fn_00189ed4((void*)(a1));
    if ((int)((u32)(t0) & 0xffff) != (int)(255)) {
        t1 = stub_00238ffc((void*)(a0), (u16)((u16)t0), (void*)(a2), (void*)(a3), (void*)(a4));
        return (int)((int)((u32)(t1) & 0xff));
    }
    t2 = (int)fn_001684d8((u32)((&g_0023a83c_0)->f_0->f_4), (void*)(a1), (void*)(a2), (void*)(a3), (void*)(a4));
    if ((int)(t2) == (int)(0)) {
        return (int)(0);
    }
    a2->f_0 = (u32)(t2);
    a3->f_0 = (u32)(0);
    return (int)(1);
}

}
