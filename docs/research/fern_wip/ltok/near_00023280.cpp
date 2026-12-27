// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00018654(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
bool fn_00036144(void*, int);
int fn_000769b4(void*, void*, int, int, int, int);
int fn_00bc31f0(void*, void*);

struct unk_00023280_l;
struct unk_00023280_l {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
    u32 f_10;
    char pad_14[48];
    u32 f_44;
};
extern char g_00023280_0[];
void* fn_00023280(void* a0, void* a1, int a2, int a3, int a4) {
    int t0;
    int t2;
    int t3;
    unk_00023280_l l;
    int v1;
    t0 = fn_00036144((void*)(a1), (int)(a4));
    l.f_c = (u32)(t0);
    l.f_10 = (u32)(a4);
    l.f_8 = (u32)(a3);
    l.f_4 = (u32)(a2);
    l.f_0 = (u32)(2);
    if ((int)(a1) != (int)(0)) {
        fn_00bc31f0((void*)(((char*)&l + 20)), (void*)(a1));
        t2 = fn_000769b4((void*)(g_00023280_0), (void*)(a1), (int)(0), (int)(-1), (int)(0), (int)(0));
        l.f_44 = (u32)(t2);
    }
    t3 = stub_00018654((void*)(a0), (void*)((&l)));
    if ((int)((u32)(t3) & 0xff) != (int)(0)) {
        v1 = (int)(l.f_c);
    } else {
        v1 = (int)(-1);
    }
    return (void*)(v1);
}

}
