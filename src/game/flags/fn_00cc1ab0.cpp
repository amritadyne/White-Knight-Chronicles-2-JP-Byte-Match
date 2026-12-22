// By hand: buffer release through a global free hook; built with -fno-strict-aliasing.
#include "wkc2.h"

extern "C" {


struct cc_buf { void* f_0; void* f_4; u32 f_8; };
extern void (*cc_free)(void*) __asm__("g_00cc1ab0_0");
void fn_00cc1ab0(cc_buf* a0) {
    if (a0->f_0) {
        cc_free(a0->f_0);
        cc_free(a0->f_4);
    }
    a0->f_0 = 0;
    a0->f_4 = 0;
    a0->f_8 = 0;
}

}
