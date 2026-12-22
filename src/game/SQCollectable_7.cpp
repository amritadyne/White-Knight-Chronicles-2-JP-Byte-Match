#include "wkc2.h"

extern "C" {

void fn_009dde98(u32, void*);

static int __attribute__((noinline)) stub_009e2d80(void* p0, void* p1) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }

struct unk_009e2ed4_a0 {
    u32 f_0;
    char pad_4[4];
    u32 f_8;
};
// fn_009e2ed4 by hand (Lark): the function returns nothing (the lift
// read the dead r3 as a result); a counted loop over 16-byte records.
void fn_009e2ed4(unk_009e2ed4_a0* a0, void* a1) {
    u32 p = a0->f_8;
    for (u32 i = 0; i < a0->f_0; i++) {
        if (FIELD(u32, p, 0) != 16777217) {
            stub_009e2d80((void*)p, a1);
        }
        p += 16;
    }
}

struct unk_009e3204_a0 {
    u32 f_0;
    char pad_4[12];
    u32 f_10;
};
void fn_009e3204(unk_009e3204_a0* a0) {
    fn_009dde98((u32)(a0->f_10), (void*)(a0->f_0 * 20));
}


void fn_009dde98_u32(u32, u32) __asm__("fn_009dde98");

struct unk_009e3240_a0 {
    u32 f_0;
    char pad_4[12];
    u32 f_10;
};
void fn_009e3240(unk_009e3240_a0* a0) {
    fn_009dde98_u32(a0->f_10, a0->f_0 * 20);
}
}
