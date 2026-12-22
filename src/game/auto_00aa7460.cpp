// Three float getters by hand (Lark): each returns one float member of a
// 72-byte element of the table a global points to; the lift returned the
// element's address and missed the final lfs f1.
#include "wkc2.h"

extern "C" {

struct auto_00aa7460_tbl {
    char pad_0[4];
    u32 f_4;
};
extern auto_00aa7460_tbl g_00aa7820_0;

struct auto_00aa7460_e72 {
    char pad_0[60];
    float f_3c;
    float f_40;
    float f_44;
};

float fn_00aa7820(int a0) {
    return ((auto_00aa7460_e72*)g_00aa7820_0.f_4)[a0].f_3c;
}

float fn_00aa7844(int a0) {
    return ((auto_00aa7460_e72*)g_00aa7820_0.f_4)[a0].f_40;
}

float fn_00aa7868(int a0) {
    return ((auto_00aa7460_e72*)g_00aa7820_0.f_4)[a0].f_44;
}
}
