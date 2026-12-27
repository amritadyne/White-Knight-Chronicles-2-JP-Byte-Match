// flags -O2
#include "wkc2.h"

extern "C" {

static void* __attribute__((noinline)) stub_000194e4(void* p0, int p1) { void* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static int __attribute__((noinline)) stub_00019bd0(void* p0, int p1) { int r; __asm__ volatile ("" : "=r"(r) : : "memory"); return r; }

int fn_0001a1b8(void* a0, u32 a1, u32 a2) {
    void* t0;
    void* t1;
    void* t2;
    void* t3;
    if ((int)(a2) != (int)(255)) {
        t0 = stub_000194e4((void*)(a0), (int)((int)a1));
        if ((int)(t0) != (int)(0)) {
            t1 = (void*)stub_00019bd0((void*)(t0), (int)((int)a2));
            if ((int)(t1) != (int)(0)) {
                if ((int)(FIELD(u8, t1, 0)) == (int)(0)) {
                    if ((int)(FIELD(u8, t1, 3)) != (int)(0)) {
                        return (int)(2);
                    }
                    return (int)(3);
                } else {
                    if ((int)(FIELD(u8, t1, 2)) != (int)(0)) {
                        if ((int)(FIELD(u8, t1, 5)) != (int)(0)) {
                            if ((int)(FIELD(u32, t1, 8)) <= (int)(0)) {
                                if ((int)(FIELD(u8, t1, 4)) == (int)(0)) {
                                    return (int)(3);
                                }
                                return (int)(0);
                            }
                            return (int)(1);
                        } else {
                            return (int)(1);
                        }
                    } else {
                        return (int)(0);
                    }
                }
            }
        }
        return (int)(2);
    }
    t2 = stub_000194e4((void*)(a0), (int)((int)a1));
    if ((int)(t2) != (int)(0)) {
        t3 = (void*)stub_00019bd0((void*)(t2), (int)(0));
        if ((int)(t3) != (int)(0)) {
            if ((int)(FIELD(u8, t3, 0)) == (int)(0)) {
                if ((int)(FIELD(u8, t3, 3)) != (int)(0)) {
                    return (int)(2);
                }
                return (int)(3);
            } else {
                if ((int)(FIELD(u8, t3, 2)) != (int)(0)) {
                    if ((int)(FIELD(u8, t3, 5)) != (int)(0)) {
                        if ((int)(FIELD(u32, t3, 8)) <= (int)(0)) {
                            if ((int)(FIELD(u8, t3, 4)) == (int)(0)) {
                                return (int)(3);
                            }
                            return (int)(0);
                        }
                        return (int)(1);
                    } else {
                        return (int)(1);
                    }
                } else {
                    return (int)(0);
                }
            }
        }
    }
    return (int)(2);
}

}
