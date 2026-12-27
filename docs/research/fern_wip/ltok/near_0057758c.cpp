// flags -O2
#include "wkc2.h"

extern "C" {

static bool __attribute__((noinline)) stub_00572684(void* p0, void* p1) { bool r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_005726c8(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static int __attribute__((noinline)) stub_005726ec(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_0057758c_a0_4;
struct unk_0057758c_a0_4 {
    char pad_0[11776];
    u32 f_2e00;
};
struct unk_0057758c_a0 {
    char pad_0[4];
    unk_0057758c_a0_4* f_4;
};
void fn_0057758c(unk_0057758c_a0* a0, void* a1) {
    int t0;
    int t2;
    void* v0;
    if ((u32)(a0->f_4->f_2e00) > (u32)(31)) {
        return;
    }
    t0 = stub_005726ec((void*)(a0), (void*)(a1));
    if ((int)((int)(short)(t0)) >= (int)(0)) {
        stub_005726c8((void*)(a0), (void*)((int)(short)(t0)));
        return;
    }
    t2 = stub_00572684((void*)(a0), (void*)((int)(short)(t0)));
    v0 = (void*)((char*)a0->f_4 + 11520);
    FIELD(void*, (char*)((char*)a0->f_4 + 11520) + (int)((int)((u32)(FIELD(u32, (char*)a0->f_4 + 11520, 256)) << 3)), 0) = (void*)(a1);
    FIELD(u16, (char*)((char*)a0->f_4 + 11520) + (int)((int)((u32)(FIELD(u32, (char*)a0->f_4 + 11520, 256)) << 3)), 4) = (u16)(0);
    FIELD(u16, (char*)((char*)a0->f_4 + 11520) + (int)((int)((u32)(FIELD(u32, (char*)a0->f_4 + 11520, 256)) << 3)), 6) = (u16)(0);
    FIELD(u32, v0, 256) = (u32)(FIELD(u32, v0, 256) + 1);
    stub_005726c8((void*)(a0), (void*)((int)(short)(t2)));
}

}
