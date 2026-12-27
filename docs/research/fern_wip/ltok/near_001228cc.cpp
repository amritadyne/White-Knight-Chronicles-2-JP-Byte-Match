// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_0011d220(void* p0, u32 p1, int p2, int p3, int p4, int p5, int p6) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6)); return r; }
static int __attribute__((noinline)) stub_0011d320(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static void __attribute__((noinline)) stub_0011d378(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
int fn_00bc54f0(void*, void*, void*);
void* fn_0105af08(void*, int);
void fn_0105af28(void*);

struct unk_001228cc_l;
struct unk_001228cc_l {
    vec f_0;
    vec f_10;
    char pad_20[8];
    u32 f_28;
};
struct unk_001228cc_a0 {
    char pad_0[16672];
    u32 f_4120;
    char pad_4124[3716];
    u8 f_4fa8;
    char pad_4fa9[779];
    u8 f_52b4;
    char pad_52b5[23];
    u32 f_52cc;
};
extern char g_001228cc_0[];
int fn_001228cc(unk_001228cc_a0* a0, int a1) {
    int t0;
    int t1;
    int t3;
    void* t5;
    unk_001228cc_l l;
    t0 = stub_0011d320((void*)(a0), (int)(9));
    if ((int)(t0) != (int)(0)) {
        return (int)(0);
    }
    l.f_28 = (u32)(a1);
    l.f_10 = (vector float){0, 0, 0, 0};
    l.f_0 = (vector float){0, 0, 0, 0};
    t1 = (int)fn_0105af08((void*)((&a0->f_4fa8)), (int)(0));
    if ((int)(t1) != (int)(0)) {
        return (int)(0);
    }
    stub_0011d378((void*)(a0));
    t3 = fn_00bc54f0((void*)((&l)), (void*)(g_001228cc_0), (void*)((&a0->f_52b4)));
    if ((int)(t3) == (int)(0)) {
        fn_0105af28((void*)((&a0->f_4fa8)));
        t5 = stub_0011d220((void*)(a0), (u32)(a0->f_52cc), (int)(0), (int)(9), (int)(0), (int)(0), (int)(0));
        if ((int)(t5) == (int)(0)) {
            return (int)(0);
        }
        a0->f_4120 = (u32)(a1);
        FIELD(u8, t5, 16) = (u8)(-1);
        return (int)(1);
    }
    fn_0105af28((void*)((&a0->f_4fa8)));
    return (int)(0);
}

}
