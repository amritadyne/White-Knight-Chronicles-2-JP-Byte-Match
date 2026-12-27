// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00a41278(int, void*, int);
int fn_00a4163c(int, void*);
static u32 __attribute__((noinline)) stub_00a46304(int p0, void* p1) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void* __attribute__((noinline)) stub_00a4635c(int p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_00a463cc_a1 {
    char pad_0[4];
    u8 f_4;
    char pad_5[3];
    u8 f_8;
    char pad_9[3];
    u8 f_c;
    char pad_d[3];
    u8 f_10;
    char pad_11[15];
    u8 f_20;
    char pad_21[7];
    u8 f_28;
    char pad_29[71];
    u8 f_70;
    char pad_71[31];
    u8 f_90;
};
void* fn_00a463cc(int a0, unk_00a463cc_a1* a1) {
    void* t4;
    void* t5;
    fn_00a4163c((int)(a0), (void*)(a1));
    fn_00a4163c((int)(a0), (void*)((&a1->f_4)));
    fn_00a4163c((int)(a0), (void*)((&a1->f_8)));
    fn_00a4163c((int)(a0), (void*)((&a1->f_c)));
    t4 = stub_00a4635c((int)(a0), (void*)((&a1->f_10)));
    if ((int)(t4) != (int)(0)) {
        return (void*)(t4);
    }
    t5 = (void*)stub_00a46304((int)(a0), (void*)((&a1->f_20)));
    if ((u32)(t5) != (u32)(0)) {
        return (void*)(t5);
    }
    fn_00a41278((int)(a0), (void*)((&a1->f_28)), (int)(72));
    fn_00a41278((int)(a0), (void*)((&a1->f_70)), (int)(32));
    fn_00a4163c((int)(a0), (void*)((&a1->f_90)));
    return (void*)(t4);
}

}
