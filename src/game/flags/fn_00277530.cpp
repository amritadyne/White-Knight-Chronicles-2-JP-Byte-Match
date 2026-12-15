#include "wkc2.h"

extern "C" {

void fn_00bc6120(u32, int, int);
int fn_00bc6130(u32, int);
int fn_00bc61c0(u32, int, void*);

struct unk_00277530_l;
struct unk_00277530_l {
    union { float v_float; u32 v_u32; } f_0;
};
struct unk_00277530_a0 {
    u32 f_0;
};
float fn_00277530(unk_00277530_a0* a0, int a1, u32 a2) {
    unk_00277530_l l;
    fn_00bc6120((u32)(a0->f_0), (int)(a1), (int)(-1));
    fn_00bc6130((u32)(a0->f_0), (int)((int)a2));
    l.f_0.v_u32 = (u32)(0);
    fn_00bc61c0((u32)(a0->f_0), (int)(-1), (void*)((&l)));
    return (float)(l.f_0.v_float);
}

}
