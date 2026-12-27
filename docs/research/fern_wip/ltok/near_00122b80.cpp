// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_0011d220(void* p0, u32 p1, int p2, int p3, int p4, int p5, int p6) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3), "r"(p4), "r"(p5), "r"(p6)); return r; }
static void* __attribute__((noinline)) stub_0011d320(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_0011d378(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_0011d428(void* p0, int p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
void fn_00bc2ee0(void*, void*, int);
bool fn_00bc5510(void*, void*, void*);
int fn_0105af08(void*, int);
void fn_0105af28_2(void*);
void fn_0105af28(void*, int, int);

struct unk_00122b80_l;
struct unk_00122b80_l {
    char pad_0[224];
    u32 f_e0;
};
struct unk_00122b80_a0 {
    char pad_0[16656];
    u32 f_4110;
    char pad_4114[3732];
    u8 f_4fa8;
    char pad_4fa9[779];
    u8 f_52b4;
    char pad_52b5[23];
    u32 f_52cc;
};
extern char g_00122b80_0[];
int fn_00122b80(unk_00122b80_a0* a0, void* a1) {
    int t0;
    int t2;
    int t5;
    void* t7;
    unk_00122b80_l l;
    if ((int)(a1) != (int)(0)) {
        t0 = (int)stub_0011d320((void*)(a0), (int)(7));
        if ((int)(t0) != (int)(0)) {
            return (int)(0);
        }
        fn_00bc2ee0((void*)((&l)), (void*)(a1), (int)(232));
        l.f_e0 = (u32)(t0);
        t2 = fn_0105af08((void*)((&a0->f_4fa8)), (int)(0));
        if ((int)(t2) != (int)(0)) {
            stub_0011d428((void*)(a0), (int)(0), (int)(4420));
            return (int)(0);
        }
        stub_0011d378((void*)(a0), (int)(0), (int)(4420));
        t5 = fn_00bc5510((void*)((&l)), (void*)(g_00122b80_0), (void*)((&a0->f_52b4)));
        if ((int)(t5) == (int)(0)) {
            fn_0105af28((void*)((&a0->f_4fa8)), (int)(t5), (int)(4420));
            t7 = stub_0011d220((void*)(a0), (u32)(a0->f_52cc), (int)(0), (int)(7), (int)(0), (int)(0), (int)(0));
            if ((int)(t7) == (int)(0)) {
                return (int)(0);
            }
            FIELD(u8, t7, 16) = (u8)(-1);
            a0->f_4110 = (u32)(t5);
            return (int)(1);
        }
        stub_0011d428((void*)(a0), (int)(t5), (int)(4420));
        fn_0105af28_2((void*)((&a0->f_4fa8)));
        return (int)(0);
    }
    return (int)(0);
}

}
