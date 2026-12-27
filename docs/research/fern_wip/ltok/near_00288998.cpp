// flags -O2
#include "wkc2.h"

extern "C" {

static u32 __attribute__((noinline)) stub_002802a4(int p0, int p1) { u32 r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }
static float __attribute__((noinline)) stub_00288918(float p0, float p1, vector float p2, vector float p3) { float r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1), "r"(p2), "r"(p3)); return r; }

int fn_00288998(void* a0, int a1, int a2, u32 a3) {
    void* t0;
    void* t1;
    float t2;
    FIELD(u32, a0, 0) = (u32)(0);
    t0 = (void*)stub_002802a4((int)(a1), (int)(a2));
    t1 = (void*)stub_002802a4((int)(a1), (int)((int)a3));
    if ((int)(t0) != (int)(0)) {
        if ((int)(t1) != (int)(0)) {
            if ((int)(FIELD(u8, t0, 0)) != (int)(0)) {
                if ((int)(FIELD(u8, t1, 0)) == (int)(0)) {
                    return (int)(0);
                }
                t2 = stub_00288918((float)(FIELD(float, t0, 220)), (float)(FIELD(float, t1, 220)), (vector float)(FIELD(vec, t1, 80)), (vector float)(FIELD(vec, t0, 80)));
                FIELD(float, a0, 0) = t2;
                return (int)(1);
            }
        }
    }
    return (int)(0);
}

}
