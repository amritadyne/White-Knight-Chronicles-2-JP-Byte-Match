// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_00a2e4f8(void* p0, void* p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static u32 __attribute__((noinline)) stub_00a2e57c(void* p0, void* p1) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_00a3103c_l;
struct unk_00a3103c_l {
    union { u32 v_u32; void* v_voidp; } f_0;
};
struct unk_00a3103c_a0 {
    char pad_0[4];
    u32 f_4;
    u32 f_8;
};
struct unk_00a3103c_a1 {
    char pad_0[1080];
    u32 f_438;
    char pad_43c[8];
    u32 f_444;
    char pad_448[4];
    u32 f_44c;
};
extern char g_00a3103c_0[];
void* fn_00a3103c(unk_00a3103c_a0* a0, unk_00a3103c_a1* a1) {
    void* t0;
    void* t1;
    unk_00a3103c_l l;
    if ((int)(a0) != (int)(0)) {
        a0->f_8 = (u32)(0);
        FIELD(u32, a0, 0) = (u32)(0);
        a0->f_4 = (u32)(0);
        if ((int)(a1) != (int)(0)) {
            t0 = stub_00a2e4f8((void*)(a0), (void*)(a1));
            if ((int)(t0) != (int)(0)) {
                return (void*)(t0);
            }
            t1 = (void*)stub_00a2e57c((void*)((&a0->f_4)), (void*)(a1));
            if ((u32)(t1) == (u32)(0)) {
                if ((int)(a1->f_444) != (int)(2)) {
                    a0->f_8 = (u32)((int)(a0->f_4) + (int)(a1->f_438));
                    return (void*)(t0);
                }
                l.f_0.v_voidp = (void*)(t0);
                ((void (*)(u32, void*))(FIELD(void*, FIELD(u32, g_00a3103c_0, 0), 88)))((u32)(a1->f_44c), (void*)((&l)));
                a0->f_8 = (u32)((int)(a0->f_4) + (int)(l.f_0.v_u32));
                return (void*)(t0);
            }
            return (void*)(t1);
        }
    }
    return (void*)(3);
}

}
