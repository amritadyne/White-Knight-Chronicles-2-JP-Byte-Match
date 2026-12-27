#include "wkc2.h"
static inline bool isn(const u8* p) { if (*p) return 1; return 0; }
extern "C" {

void* fn_00034814(void*, int, void*, int);
void* fn_003a1854(void*, u32);


struct unk_007fadc4_g78dc;
struct unk_007fadc4_g78e0;
struct unk_007fadc4_g78dc_0;
struct unk_007fadc4_g78e0_0;
struct unk_007fadc4_g78dc_0_6c;
struct unk_007fadc4_g78e0_0_4c;
struct unk_007fadc4_g78dc_0_6c_8;
struct unk_007fadc4_g78dc {
    unk_007fadc4_g78dc_0* f_0;
};
struct unk_007fadc4_g78e0 {
    unk_007fadc4_g78e0_0* f_0;
};
struct unk_007fadc4_g78dc_0 {
    char pad_0[108];
    unk_007fadc4_g78dc_0_6c* f_6c;
};
struct unk_007fadc4_g78e0_0 {
    char pad_0[76];
    unk_007fadc4_g78e0_0_4c* f_4c;
};
struct unk_007fadc4_g78dc_0_6c {
    char pad_0[8];
    unk_007fadc4_g78dc_0_6c_8* f_8;
};
struct unk_007fadc4_g78e0_0_4c {
    char pad_0[4672];
    u16 f_1240;
};
struct unk_007fadc4_g78dc_0_6c_8 {
    char pad_0[268];
    u32 f_10c;
};
struct unk_007fadc4_vc0 {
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
    virtual void vf15();
    virtual void vf16();
    virtual void vf17();
    virtual void vf18();
    virtual void* vf19(int);
};
extern unk_007fadc4_g78dc g_007fadc4_0;
extern unk_007fadc4_g78e0 g_007fadc4_1;
extern char g_007fadc4_2[];
extern "C" int fn_007fadc4(void) {
    void* t0;
    void* t1;
    void* t2;
    if ((int)((&g_007fadc4_0)->f_0->f_6c) != (int)(0)) {
        if ((int)((&g_007fadc4_0)->f_0->f_6c->f_8) != (int)(0)) {
            if ((int)((&g_007fadc4_0)->f_0->f_6c->f_8->f_10c) != (int)(0)) {
                if ((int)((&g_007fadc4_1)->f_0->f_4c) != (int)(0)) {
                    t0 = fn_003a1854((void*)((&g_007fadc4_0)->f_0->f_6c->f_8->f_10c), (u32)((&g_007fadc4_1)->f_0->f_4c->f_1240));
                    if ((int)(t0) != (int)(0)) {
                        t1 = ((unk_007fadc4_vc0*)(t0))->vf19((int)(3));
                        t2 = fn_00034814((void*)(t1), (int)(0), (void*)(g_007fadc4_2), (int)(0));
                        
                        return isn((u8*)t2) ? 0 : 1;
                    }
                }
            }
        }
    }
    return (int)(1);
}

}

