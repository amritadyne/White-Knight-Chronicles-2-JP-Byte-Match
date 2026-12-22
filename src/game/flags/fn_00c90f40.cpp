// By hand: the indirect call passes this; built with -fno-strict-aliasing.
#include "wkc2.h"

extern "C" {


struct unk_00c90f40_a0 {
    void* f_0;
};
extern char g_00c90f40_0[];
extern char g_00c90f40_1[];
void fn_00c90f40(unk_00c90f40_a0* a0) {
    a0->f_0 = (void*)(g_00c90f40_1);
    ((void (*)(void*))(FIELD(u32, g_00c90f40_0, 0)))((void*)a0);
}

}
