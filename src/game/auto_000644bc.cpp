#include "wkc2.h"
extern "C" {
int fn_00064c10(void* a0, int a1) {
    int v0;
    if (a1 != 6) {
        if (a1 == 7) return -255;
        for (v0 = 0; v0 < 6; v0++)
            if (FIELD(int, (char*)a0 + v0 * 48, 0) == a1) return v0;
    }
    return -1;
}


struct unk_00064cb4_l;
struct unk_00064cb4_l {
    u16 f_0;
};
struct e_64cb4 { u32 f_0; u32 f_4; char rest[40]; };
struct unk_00064cb4_a0 {
    e_64cb4 e[6];
    u32 f_120;
};
struct unk_00064cb4_vc0 {
    virtual void vf0();
    virtual void vf1();
    virtual int vf2(int, int, void*);
};
struct unk_00064cb4_vc1 {
    virtual void vf0();
    virtual void vf1();
    virtual int vf2(int, int, void*);
};
int fn_00064cb4(unk_00064cb4_a0* a0, int a1, int a2, void* a3) {
    unk_00064cb4_l l;
    l.f_0 = 0;
    for (int i = 0; i < 6; i++) {
        if ((u8)((unk_00064cb4_vc0*)a0->e[i].f_4)->vf2(a1, a2, &l)) {
            *(u32*)a3 = l.f_0;
            return 1;
        }
    }
    if ((u8)((unk_00064cb4_vc1*)a0->f_120)->vf2(a1, a2, &l)) {
        *(u32*)a3 = l.f_0;
        return 1;
    }
    return 0;
}

}
