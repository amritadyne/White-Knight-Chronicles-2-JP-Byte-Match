// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00a41278(int, void*, int);
int fn_00a413ac(int, int);
int fn_00a4163c(int, void*);
static int __attribute__((noinline)) stub_00a6d5f8(int p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_00a7338c(int p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }

struct unk_00a73d20_l;
struct unk_00a73d20_a1_0;
struct unk_00a73d20_l {
    u32 f_0;
    u32 f_4;
};
struct unk_00a73d20_a1_0 {
    char pad_0[452];
    u8 f_1c4;
};
struct unk_00a73d20_a1 {
    unk_00a73d20_a1_0* f_0;
};
void fn_00a73d20(int a0, unk_00a73d20_a1* a1) {
    unk_00a73d20_l l;
    unk_00a73d20_a1_0* v0;
    FIELD(void*, &l, 0) = (void*)(a1->f_0);
    l.f_4 = (u32)(172);
    v0 = (unk_00a73d20_a1_0*)(a1->f_0);
    stub_00a7338c((int)(a0), (void*)((&l)));
    l.f_4 = (u32)(276);
    FIELD(void*, &l, 0) = (void*)((char*)v0 + 172);
    stub_00a6d5f8((int)(a0), (void*)((&l)));
    fn_00a4163c((int)(a0), (void*)((char*)v0 + 448));
    fn_00a41278((int)(a0), (void*)((&v0->f_1c4)), (int)(21));
    fn_00a413ac((int)(a0), (int)(3));
}

}
