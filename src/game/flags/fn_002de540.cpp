#include "wkc2.h"

extern "C" {


struct unk_002de540_a0 {
    u32 f_0;
    u32 f_4;
    u32 f_8;
    u32 f_c;
};
void fn_002de540(unk_002de540_a0* a0, float f0, int a2, int a3, int a4, int a5) {
    a0->f_0 = (u32)(({ union { float f; u32 u; } _u; _u.f = (f0); _u.u; }));
    a0->f_c = (u32)(a5);
    a0->f_4 = (u32)(a2);
    a0->f_8 = (u32)((u32)((u32)(a3) << 16) | (u32)(a4));
}

}
