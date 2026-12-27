// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00a3cfac(void*, void*);
int fn_00a401d8(void*, void*);
int fn_00a402dc(void*, void*);
static int __attribute__((noinline)) stub_00a5265c(u32 p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void* __attribute__((noinline)) stub_00a527d8(void* p0, int p1, int p2) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2)); return r; }
static u32 __attribute__((noinline)) stub_00a53ea4(void* p0, int p1, int p2) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_00a53f38_l;
struct unk_00a53f38_l {
    u16 f_0;
    u16 f_2;
    u32 f_4;
};
struct unk_00a53f38_a0 {
    char pad_0[8];
    u32 f_8;
    char pad_c[88];
    u32 f_64;
    u32 f_68;
    u8 f_6c;
    char pad_6d[7];
    u32 f_74;
    u32 f_78;
};
struct unk_00a53f38_a2 {
    char pad_0[2];
    u8 f_2;
    char pad_3[3];
    u8 f_6;
    char pad_7[1];
    u8 f_8;
};
void* fn_00a53f38(unk_00a53f38_a0* a0, int a1, unk_00a53f38_a2* a2, int a3) {
    int t0;
    void* t5;
    void* t6;
    unk_00a53f38_l l;
    t0 = stub_00a5265c((u32)(a0->f_78));
    if ((int)(t0) == (int)(0)) {
        return (void*)(52013);
    }
    fn_00a401d8((void*)(a2), (void*)((&l.f_2)));
    a0->f_64 = (u32)(l.f_2);
    fn_00a402dc((void*)((&a2->f_2)), (void*)((&l.f_4)));
    a0->f_68 = (u32)(l.f_4);
    fn_00a401d8((void*)((&a2->f_6)), (void*)((&l)));
    a0->f_74 = (u32)(l.f_0);
    fn_00a3cfac((void*)((&a0->f_6c)), (void*)((&a2->f_8)));
    if ((int)(a3) != (int)(24)) {
        t5 = stub_00a527d8((void*)(a0), (int)(1), (int)(0));
        if ((int)(t5) != (int)(0)) {
            return (void*)(t5);
        }
        return (void*)((u32)(t5) | 0xcb32);
    }
    t6 = (void*)stub_00a53ea4((void*)(a0), (int)(1), (int)(0));
    if ((u32)(t6) != (u32)(0)) {
        return (void*)(t6);
    }
    a0->f_8 = (u32)(7);
    return (void*)(0);
}

}
