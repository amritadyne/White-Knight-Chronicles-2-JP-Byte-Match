// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00048e64(void*, int, int);
int fn_0004dfc8(void*, u32, void*, int, int);
static int __attribute__((noinline)) stub_007182e0(void* p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_0071ae60_a0 {
    char pad_0[44];
    u32 f_2c;
};
struct unk_0071ae60_a1 {
    char pad_0[404];
    u32 f_194;
};
void fn_0071ae60(unk_0071ae60_a0* a0, unk_0071ae60_a1* a1, int a2) {
    void* t0;
    void* t4;
    int t5;
    u32 v0;
    void* v1;
    int v2;
    v0 = (u32)(a1->f_194);
    v1 = (void*)(a0->f_2c + 1000);
    t0 = fn_00048e64((void*)(v1), (int)(1072), (int)(320));
    for (v2 = 0; v2 < 5; v2++) {
        fn_0004dfc8((void*)(v1), (u32)(v0), (void*)((char*)t0 + (int)(v2) * 1), (int)(1), (int)(0));
    }
    fn_0004dfc8((void*)(v1), (u32)(v0), (void*)(1086), (int)(1), (int)(0));
    fn_0004dfc8((void*)(v1), (u32)(v0), (void*)(1093), (int)(1), (int)(0));
    t4 = (void*)stub_007182e0((void*)(a0), (void*)(a1), (int)((int)(short)(a2)));
    if ((int)(t4) != (int)(1087)) {
        t5 = fn_0004dfc8((void*)(v1), (u32)(v0), (void*)(t4), (int)(1), (int)(1));
    }
}

}
