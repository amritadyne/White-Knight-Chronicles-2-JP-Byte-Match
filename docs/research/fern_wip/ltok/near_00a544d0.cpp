// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00a3cfac(void*, void*);
int fn_00a40130(void*, void*);
int fn_00a401d8(void*, void*);
void* fn_00a49664(u8);
static int __attribute__((noinline)) stub_00a5265c(u32 p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static int __attribute__((noinline)) stub_00a527d8(void* p0, void* p1, int p2) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_00a544d0_l;
struct unk_00a544d0_l {
    u8 f_0;
    char pad_1[1];
    u16 f_2;
};
struct unk_00a544d0_a0 {
    char pad_0[108];
    u8 f_6c;
    char pad_6d[7];
    u32 f_74;
    u32 f_78;
};
struct unk_00a544d0_a2 {
    char pad_0[1];
    u8 f_1;
    char pad_2[1];
    u8 f_3;
};
void* fn_00a544d0(unk_00a544d0_a0* a0, int a1, unk_00a544d0_a2* a2, int a3) {
    int t0;
    void* t2;
    void* t5;
    void* t6;
    unk_00a544d0_l l;
    t0 = stub_00a5265c((u32)(a0->f_78));
    if ((int)(t0) == (int)(0)) {
        return (void*)(52013);
    }
    fn_00a40130((void*)(a2), (void*)((&l)));
    t2 = fn_00a49664((u8)(l.f_0));
    fn_00a401d8((void*)((&a2->f_1)), (void*)((&l.f_2)));
    a0->f_74 = (u32)(l.f_2);
    fn_00a3cfac((void*)((&a0->f_6c)), (void*)((&a2->f_3)));
    if ((int)(a3) != (int)(19)) {
        t5 = (void*)stub_00a527d8((void*)(a0), (void*)(1), (int)(0));
        if ((int)(t5) != (int)(0)) {
            return (void*)(t5);
        }
        return (void*)((u32)(t5) | 0xcb32);
    }
    t6 = (void*)stub_00a527d8((void*)(a0), (void*)(t2), (int)(0));
    return (void*)(t6);
}

}
