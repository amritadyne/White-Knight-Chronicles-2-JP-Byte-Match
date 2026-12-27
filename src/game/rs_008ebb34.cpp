#include "wkc2.h"

extern "C" {
void* memset(void*, int, unsigned long) __asm__("fn_00bc80a0");

void fn_0082cc24(void*, void*, int, void*);
int fn_0082eec0(void*, void*, void*, void*, void*, void*, void*);
void fn_00bc80a0(void*, int, int);
void* fn_00bc80d0(u32, u32);
void fn_00bc8110(void*, void*, int, int, int);
void fn_00bc87b0(void*, void*, int, int, int);

struct unk_008ebb34_l;
struct unk_008ebb34_gm582c;
struct unk_008ebb34_a0_28;
struct unk_008ebb34_gm582c_0;
struct unk_008ebb34_a0_28_113c;
struct unk_008ebb34_gm582c_0_6c;
struct unk_008ebb34_gm582c_0_6c_8;
struct unk_008ebb34_l {
    char pad_0[116];
    u32 f_74;
    u32 f_78;
    u32 f_7c;
    u32 f_80;
    u32 f_84;
    char pad_88[4];
    u32 f_8c;
    u32 f_90;
    u32 f_94;
    u32 f_98;
    u32 f_9c;
    u32 f_a0;
    u32 f_a4;
    u32 f_a8;
    u32 f_ac;
    u32 f_b0;
    u32 f_b4;
    u32 f_b8;
    u32 f_bc;
    u32 f_c0;
    u32 f_c4;
    u32 f_c8;
    u32 f_cc;
    u32 f_d0;
    u32 f_d4;
    u32 f_d8;
    u32 f_dc;
    u32 f_e0;
    u32 f_e4;
    u32 f_e8;
    u32 f_ec;
    u32 f_f0;
    u32 f_f4;
    u32 f_f8;
    u32 f_fc;
    u32 f_100;
    u32 f_104;
    u32 f_108[5];
    void* f_11c;
    void* f_120;
    void* f_124;
    void* f_128;
    void* f_12c;
    void* f_130;
    void* f_134;
    char pad_138[52];
};
struct unk_008ebb34_gm582c {
    unk_008ebb34_gm582c_0* f_0;
};
struct unk_008ebb34_a0_28 {
    char pad_0[4412];
    unk_008ebb34_a0_28_113c* f_113c;
};
struct unk_008ebb34_gm582c_0 {
    char pad_0[108];
    unk_008ebb34_gm582c_0_6c* f_6c;
};
struct unk_008ebb34_a0_28_113c {
    char pad_0[80];
    u32 f_50;
};
struct unk_008ebb34_gm582c_0_6c {
    char pad_0[8];
    unk_008ebb34_gm582c_0_6c_8* f_8;
};
struct unk_008ebb34_gm582c_0_6c_8 {
    char pad_0[40];
    u32 f_28;
};
struct unk_008ebb34_a0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual int vf4(int);
    char pad_4[36];
    unk_008ebb34_a0_28* f_28;
    char pad_2c[80];
    u16 f_7c;
    char pad_7e[130];
    u8 f_100;
    bool f_101;
    char pad_102[1464];
    u8 f_6ba;
    char pad_6bb[255];
    u8 f_7ba;
    char pad_7bb[127];
    u8 f_83a;
    char pad_83b[511];
    u8 f_a3a;
    char pad_a3b[511];
    u8 f_c3a;
    char pad_c3b[511];
    u8 f_e3a;
    char pad_e3b[511];
    u8 f_103a;
    char pad_103b[511];
    u8 f_123a;
};
struct unk_008ebb34_a2 {
    char pad_0[404];
    u32 f_194;
};
extern unk_008ebb34_gm582c g_008ebb34_0;
int fn_008ebb34(unk_008ebb34_a0* a0, int a1, unk_008ebb34_a2* a2, int a3, int a4, int a5) {
    if (a2 == 0) return 1;
a0->f_101 = 0; a0->f_7c = 0; void* v0 = (void*)a2->f_194;unk_008ebb34_a0_28_113c* v1 = a0->f_28->f_113c; if (v1 == 0) return 4; void* t2;
fn_00bc87b0(a2, v0, 54, 119, 117);
            a0->vf4((int)(0));
            t2 = fn_00bc80d0((u32)((&g_008ebb34_0)->f_0->f_6c->f_8->f_28), (u32)(v1->f_50));
            a0->vf4((int)(0));
            if (a0->f_100 == 0) {
                a0->f_123a = (u8)(1);
                memset((&a0->f_6ba), 0, 256);
                memset((&a0->f_83a), 0, 512);
                memset((&a0->f_a3a), 0, 512);
                memset((&a0->f_c3a), 0, 512);
                memset((&a0->f_7ba), 0, 128);
                memset((&a0->f_e3a), 0, 512);
                memset((&a0->f_103a), 0, 512);
                fn_00bc8110((void*)(a2), (void*)(v0), (int)(63), (int)(1), (int)(0));
                fn_00bc8110((void*)(a2), (void*)(v0), (int)(122), (int)(1), (int)(0));
                unk_008ebb34_l l;
                memset((&l), 0, 364);
                l.f_74 = (u32)(54);
                l.f_78 = (u32)(57);
                l.f_7c = (u32)(66);
                l.f_80 = (u32)(159);
                l.f_84 = (u32)(162);
                l.f_8c = (u32)(160);
                l.f_90 = (u32)(161);
                l.f_94 = (u32)(91);
                l.f_98 = (u32)(174);
                l.f_9c = (u32)(175);
                l.f_a0 = (u32)(176);
                l.f_a4 = (u32)(177);
                l.f_a8 = (u32)(156);
                l.f_ac = (u32)(157);
                l.f_b0 = (u32)(158);
                l.f_b4 = (u32)(127);
                l.f_bc = (u32)(129);
                l.f_c0 = (u32)(145);
                l.f_c4 = (u32)(61);
                l.f_c8 = (u32)(141);
                l.f_cc = (u32)(139);
                l.f_d0 = (u32)(142);
                l.f_d4 = (u32)(143);
                l.f_ec = (u32)(64);
                l.f_f0 = (u32)(67);
                l.f_f4 = (u32)(74);
                l.f_fc = (u32)(165);
                l.f_100 = (u32)(166);
                l.f_f8 = (u32)(164);
                l.f_104 = (u32)(92);
                l.f_d8 = (u32)(93);
                l.f_dc = (u32)(178);
                l.f_b8 = (u32)(128);
                l.f_e0 = (u32)(137);
                l.f_e4 = (u32)(130);
                l.f_e8 = (u32)(131);
                fn_00bc8110((void*)(a2), (void*)(v0), (int)(178), (int)(1), (int)(0));
                l.f_11c = (void*)((&a0->f_6ba));
                l.f_120 = (void*)((&a0->f_7ba));
                l.f_128 = (void*)((&a0->f_a3a));
                l.f_12c = (void*)((&a0->f_c3a));
                l.f_130 = (void*)((&a0->f_e3a));
                l.f_134 = (void*)((&a0->f_103a));
                l.f_124 = (void*)((&a0->f_83a));
                fn_0082eec0((void*)(a2), (void*)(v0), (void*)(t2), (void*)((&l)), (void*)((&a0->f_83a)), (void*)((&a0->f_a3a)), (void*)((&a0->f_c3a)));
                __typeof__(a0->f_123a) r1 = a0->f_123a;
                __typeof__(r1) r0 = a0->f_123a;
                fn_0082cc24((void*)(a2), (void*)(v0), (int)((int)(signed char)(r0)), (void*)((&l)));
                a0->f_100 = (u8)(1);
            }
            return 2;
}

}
