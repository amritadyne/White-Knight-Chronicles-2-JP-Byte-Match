#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_004a0890(int p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_004a09cc_l;
struct unk_004a09cc_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    u32 f_14;
    u32 f_18;
    u32 f_1c;
    u16 f_20;
};
void* fn_004a09cc(int a0, int a1, int a2, int a3, int a4, int a5, int a6) {
    void* t0;
    unk_004a09cc_l l;
    l.f_0 = (u32)(a1);
    l.f_8 = (u32)(a2);
    l.f_1c = (u32)(0);
    l.f_14 = (u32)(0);
    l.f_18 = (u32)(0);
    l.f_4 = (u32)(a3);
    l.f_c = (u32)(a5);
    l.f_20 = (u16)(a4);
    l.f_10 = (u32)(a6);
    t0 = stub_004a0890((int)(a0), (void*)((&l)));
    return (void*)(t0);
}

}
