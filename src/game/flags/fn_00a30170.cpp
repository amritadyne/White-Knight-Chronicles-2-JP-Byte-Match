#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a2e6f8(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }

struct unk_00a30170_l;
struct unk_00a30170_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
struct unk_00a30170_a0 {
    char pad_0[1092];
    u32 f_444;
    char pad_448[4];
    u32 f_44c;
};
extern char g_00a30170_0[];
void* fn_00a30170(unk_00a30170_a0* a0, int a1, void* a2, void* a3, void* a4, void* a5) {
    void* t0;
    void* t1;
    unk_00a30170_l l;
    if ((int)(a0->f_444) != (int)(2)) {
        return (void*)(14);
    }
    t0 = ((void* (*)(u32, u16, void*, void*, void*, void*))(FIELD(void*, FIELD(u32, g_00a30170_0, 0), 32)))((u32)(a0->f_44c), (u16)((u16)a1), (void*)((&l)), (void*)((&l.f_4)), (void*)((&l.f_8)), (void*)((&l.f_c)));
    t1 = stub_00a2e6f8((void*)(t0));
    if ((int)(t1) != (int)(0)) {
        return (void*)(t1);
    }
    if ((int)(a2) != (int)(0)) {
        FIELD(u32, a2, 0) = (u32)(l.f_0);
    }
    if ((int)(a4) != (int)(0)) {
        FIELD(u32, a4, 0) = (u32)(l.f_8);
    }
    if ((int)(a3) != (int)(0)) {
        FIELD(u32, a3, 0) = (u32)(l.f_4);
    }
    if ((int)(a5) == (int)(0)) {
        return (void*)(t1);
    }
    FIELD(u32, a5, 0) = (u32)(l.f_c);
    return (void*)(t1);
}

}
