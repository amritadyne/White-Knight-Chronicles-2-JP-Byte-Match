// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_000f3cc0_2(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void* __attribute__((noinline)) stub_000f3cc0(void* p0) { void* r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static void __attribute__((noinline)) stub_000f3f6c(void* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
void* fn_00bc5120(void*, void*, int);
int fn_0105af08(u32, int);
void fn_0105af28(u32);

struct unk_000f5968_l;
struct unk_000f5968_l {
    u32 f_0;
};
struct unk_000f5968_a0 {
    char pad_0[20924];
    u32 f_51bc;
};
u32 fn_000f5968(unk_000f5968_a0* a0, u32 a1) {
    int t0;
    int t1;
    void* t2;
    void* t3;
    unk_000f5968_l l;
    if ((int)(a1) >= (int)(0)) {
        t0 = (int)stub_000f3cc0((void*)(a0));
        if ((int)(t0) != (int)(0)) {
            t1 = fn_0105af08((u32)(a0->f_51bc), (int)(0));
            if ((int)(t1) != (int)(0)) {
                return (u32)((u32)(0) & 0x3);
            }
            t2 = stub_000f3cc0_2((void*)(a0));
            t3 = fn_00bc5120((void*)((&l)), (void*)(t2), (int)((int)a1));
            fn_0105af28((u32)(a0->f_51bc));
            if ((int)(t3) == (int)(0)) {
                if ((u32)(l.f_0 + -4) <= (u32)(1)) {
                    return (u32)((u32)(2) & 0x3);
                }
                return (u32)((u32)((u32)(__builtin_abs((int)((u32)(l.f_0) ^ 0x3)) + -1) >> 31) & 0x3);
            }
            stub_000f3f6c((void*)(a0), (void*)(t3), (int)(4307));
            return (u32)((u32)(0) & 0x3);
        }
    }
    return (u32)((u32)(0) & 0x3);
}

}
