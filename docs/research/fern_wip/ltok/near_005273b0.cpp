// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00527334(void* p0, u32 p1) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

struct unk_005273b0_a0 {
    char pad_0[3384];
    u8 f_d38;
    char pad_d39[199];
    u8 f_e00;
};
struct unk_005273b0_a1 {
    char pad_0[4];
    u32 f_4;
};
void* fn_005273b0(unk_005273b0_a0* a0, unk_005273b0_a1* a1) {
    void* t0;
    u32 v0;
    void* v1;
    void* v2;
    int v3;
    if ((u32)(a1) == (u32)(0)) {
    } else {
        t0 = (void*)stub_00527334((void*)(a0), (u32)(a1->f_4));
        if ((int)(t0) != (int)(0)) {
            if ((int)(a0->f_e00) != (int)(0)) {
                if ((int)(FIELD(u32, (&a0->f_d38), 32)) == (int)(FIELD(u32, t0, 12))) {
                    return (void*)((&a0->f_d38));
                }
                v0 = (u32)(FIELD(u32, (&a0->f_d38), 32));
                v1 = (void*)((&a0->f_d38));
                v2 = (void*)((&a0->f_d38));
                v3 = (int)(0);
                for (;;) {
                    if ((int)((u32)(v3 + 1) & 0xff) == (int)(a0->f_e00)) {
                        return (void*)(0);
                    }
                    v0 = (u32)(FIELD(u32, (char*)v2 + 40, 32));
                    v1 = (void*)((char*)v2 + 40);
                    v2 = (void*)((char*)v2 + 40);
                    v3 = (int)(v3 + 1);
                    if ((int)(v0) == (int)(FIELD(u32, t0, 12))) {
                        break;
                    }
                }
                return (void*)(v1);
            }
        }
    }
    return (void*)(0);
}

}
