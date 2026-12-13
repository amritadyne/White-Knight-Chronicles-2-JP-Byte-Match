#include "wkc2.h"

extern "C" {

void fn_009dde98(u32, void*);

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
