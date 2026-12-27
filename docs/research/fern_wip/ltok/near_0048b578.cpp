// flags -O2
#include "wkc2.h"

extern "C" {

void* fn_00041b4c(void*);
void* fn_00041bd0(void*);
void* fn_000769b4(void*, void*, int, int, int, int);
static int __attribute__((noinline)) stub_004873f8(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static void* __attribute__((noinline)) stub_00487454(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static int __attribute__((noinline)) stub_00488148(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_0048b578_gm7f8;
struct unk_0048b578_gm7f8_b4;
struct unk_0048b578_gm7f8 {
    char pad_0[180];
    unk_0048b578_gm7f8_b4* f_b4;
};
struct unk_0048b578_gm7f8_b4 {
    char pad_0[1];
    u8 f_1;
    u8 f_2;
    char pad_3[1];
    u32 f_4;
    u8 f_8;
};
struct unk_0048b578_a0 {
    char pad_0[8];
    u8 f_8;
};
extern unk_0048b578_gm7f8 g_0048b578_0;
extern char g_0048b578_1[];
int fn_0048b578(unk_0048b578_a0* a0) {
    int t0;
    void* t1;
    void* t2;
    void* t3;
    unk_0048b578_gm7f8_b4* v0;
    u32 v1;
    (&g_0048b578_0)->f_b4->f_4 = (u32)(-1);
    t0 = (int)stub_00487454((void*)((&g_0048b578_0)->f_b4));
    if ((int)(t0) != (int)(0)) {
        t1 = fn_00041b4c((void*)(a0));
        t2 = fn_00041bd0((void*)((&a0->f_8)));
        t3 = fn_000769b4((void*)(g_0048b578_1), (void*)(t2), (int)(0), (int)(-1), (int)(0), (int)(0));
        stub_004873f8((void*)((&g_0048b578_0)->f_b4), (void*)(t3));
        v0 = (unk_0048b578_gm7f8_b4*)((&g_0048b578_0)->f_b4);
        v0->f_8 = (u8)(0);
        if ((int)((&g_0048b578_0)->f_b4->f_4) != (int)(0)) {
            if ((int)((&g_0048b578_0)->f_b4->f_4) != (int)(3)) {
                if ((int)(v0->f_1) != (int)(0)) {
                    v0->f_8 = (u8)(1);
                    return (int)(0);
                }
                if ((int)(v0->f_2) == (int)(0)) {
                    stub_00488148((void*)(v0), (void*)(t1));
                    return (int)(1);
                }
                v0->f_8 = (u8)(1);
                return (int)(0);
            }
            if ((int)(v0->f_2) != (int)(0)) {
                stub_00488148((void*)(v0), (void*)(t1));
                return (int)(1);
            }
            v0->f_8 = (u8)(1);
            return (int)(0);
        }
        if ((int)(v0->f_1) == (int)(0)) {
            v1 = (u32)((&g_0048b578_0)->f_b4->f_4);
            v0->f_8 = (u8)(1);
            return (int)((int)v1);
        }
        stub_00488148((void*)(v0), (void*)(t1));
        return (int)(1);
    }
    return (int)(0);
}

}
