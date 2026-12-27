// flags -O2
#include "wkc2.h"

extern "C" {

int fn_00048e64(void*, u32, int, int, int);
void fn_0004dfc8(void*, u32, u32, int, int);
bool fn_0004ff0c(void*, u32, void*);
void fn_006aee2c(u32, void*, u32, u32, void*, void*, void*, float);
void fn_006bc2d0(u32, u32);

struct unk_006e4820_g4b68;
struct unk_006e4820_g4b68 {
    char pad_0[100];
    u32 f_64;
};
struct unk_006e4820_a0 {
    virtual void vf0();
    virtual void vf1();
    virtual void vf2();
    virtual void vf3();
    virtual void vf4();
    virtual void vf5();
    virtual void vf6();
    virtual void vf7();
    virtual void vf8();
    virtual void vf9();
    virtual void vf10();
    virtual void vf11();
    virtual void vf12();
    virtual void vf13();
    virtual void vf14();
    virtual void* vf15(void);
    char pad_4[32];
    u32 f_24;
    char pad_28[540];
    u32 f_244;
    char pad_248[10];
    u8 f_252;
    char pad_253[1];
    u8 f_254;
    char pad_255[3];
    u8 f_258;
    char pad_259[11];
    u8 f_264;
    u8 f_265;
    char pad_266[34];
    u32 f_288;
};
struct unk_006e4820_a2 {
    char pad_0[404];
    u32 f_194;
};
extern unk_006e4820_g4b68 g_006e4820_0;
int fn_006e4820(unk_006e4820_a0* a0, int a1, unk_006e4820_a2* a2) {
    void* t0;
    int t2;
    int t3;
    u32 v0;
    u16 v1;
    v0 = (u32)(a2->f_194);
    t0 = a0->vf15();
    fn_006aee2c((u32)(a0->f_24), (void*)(a2), (u32)(v0), (u32)(a0->f_244), (void*)((&a0->f_258)), (void*)((&a0->f_252)), (void*)((&a0->f_254)), (float)(1.0f));
    if ((int)(a0->f_264) != (int)(0)) {
        t2 = fn_00048e64((void*)(a2), (u32)(a0->f_288), (int)(380), (int)(1), (int)(1));
        t3 = fn_0004ff0c((void*)(a2), (u32)(v0), (void*)((int)(t2) + (int)((int)(short)(FIELD(u16, t0, 2)))));
        if ((int)((u32)(t3) & 0xff) == (int)(0)) {
            v1 = (u16)(FIELD(u16, t0, 2));
            a0->f_264 = (u8)((u32)(t3) & 0xff);
            if ((int)(v1) != (int)(5)) {
                return (int)(4);
            }
            a0->f_265 = (u8)(1);
            return (int)(4);
        }
        return (int)(3);
    }
    fn_0004dfc8((void*)(a2), (u32)(v0), (u32)(a0->f_244), (int)(1), (int)(1));
    fn_006bc2d0((u32)(a0->f_24), (u32)((&g_006e4820_0)->f_64));
    return (int)(3);
}

}
