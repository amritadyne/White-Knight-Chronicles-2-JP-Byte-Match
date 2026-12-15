#include "wkc2.h"

extern "C" {

void fn_00bc6120(u32, int, int);
int fn_00bc6130(u32, int);
int fn_00bc61b0(u32, int, void*);

struct unk_002774b8_l;
struct unk_002774b8_l {
    u32 f_0;
};
struct unk_002774b8_a0 {
    u32 f_0;
};
int fn_002774b8(unk_002774b8_a0* a0, int a1, u32 a2) {
    unk_002774b8_l l;
    fn_00bc6120((u32)(a0->f_0), (int)(a1), (int)(-1));
    fn_00bc6130((u32)(a0->f_0), (int)((int)a2));
    l.f_0 = (u32)(0);
    fn_00bc61b0((u32)(a0->f_0), (int)(-1), (void*)((&l)));
    return (int)((int)l.f_0);
}

}
