#include "wkc2.h"

extern "C" {

void fn_00bc2f30(u32, int, int);

struct unk_003f3448_a0_8;
struct unk_003f3448_a0_8 {
    u8 f_0;
};
struct unk_003f3448_a0 {
    char pad_0[4];
    u32 f_4;
    unk_003f3448_a0_8* f_8;
};
int fn_003f3448(unk_003f3448_a0* a0) {
    void* memset(void*, int, unsigned int) __asm__("fn_00bc2f30");
    memset((void*)(a0->f_4), 0, 68);
    a0->f_8->f_0 = (u8)(0);
    return (int)(1);
}

}
