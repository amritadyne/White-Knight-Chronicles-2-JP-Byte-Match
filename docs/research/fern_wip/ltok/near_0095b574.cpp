// flags -O2
#include "wkc2.h"

extern "C" {

static int __attribute__((noinline)) stub_00956b94(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static void __attribute__((noinline)) stub_0095a964(void* p0, float p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
int fn_00bc8a60(void*);
void* fn_00bcc620(void*);
int fn_00bcc9e0(void);
int fn_00bcc9f0(void*, void*);
bool fn_00bcca00(void*);

struct unk_0095b574_gm4390;
struct unk_0095b574_gm4390_0;
struct unk_0095b574_gm4390_0_6c;
struct unk_0095b574_gm4390_0_6c_8;
struct unk_0095b574_gm4390_0_6c_8_114;
struct unk_0095b574_gm4390_0_6c_8_114_4;
struct unk_0095b574_gm4390 {
    unk_0095b574_gm4390_0* f_0;
};
struct unk_0095b574_gm4390_0 {
    char pad_0[108];
    unk_0095b574_gm4390_0_6c* f_6c;
    char pad_70[16];
    u32 f_80;
};
struct unk_0095b574_gm4390_0_6c {
    char pad_0[8];
    unk_0095b574_gm4390_0_6c_8* f_8;
};
struct unk_0095b574_gm4390_0_6c_8 {
    char pad_0[276];
    unk_0095b574_gm4390_0_6c_8_114* f_114;
};
struct unk_0095b574_gm4390_0_6c_8_114 {
    char pad_0[4];
    unk_0095b574_gm4390_0_6c_8_114_4* f_4;
};
struct unk_0095b574_gm4390_0_6c_8_114_4 {
    u32 f_0;
};
struct unk_0095b574_a0 {
    char pad_0[2536];
    u8 f_9e8;
    char pad_9e9[767];
    u8 f_ce8;
};
extern unk_0095b574_gm4390 g_0095b574_0;
int fn_0095b574(unk_0095b574_a0* a0, float f0) {
    int t1;
    int t4;
    int t6;
    int t8;
    int t9;
    void* t10;
    int t11;
    unk_0095b574_gm4390_0_6c_8_114* v0;
    u32 v1;
    int v2;
    void* v3;
    fn_00bc8a60((void*)(a0));
    v0 = (unk_0095b574_gm4390_0_6c_8_114*)((&g_0095b574_0)->f_0->f_6c->f_8->f_114);
    t1 = fn_00bcc9e0();
    if ((int)((u32)(t1) & 0xff) != (int)(0)) {
        stub_0095a964((void*)(a0), (float)(f0), (int)(0));
        if ((int)(FIELD(u32, (int)((&g_0095b574_0)->f_0->f_80) + 851968, 4044)) != (int)(0)) {
            if ((int)(FIELD(u32, (int)((&g_0095b574_0)->f_0->f_80) + 851968, 4044) + 21216) != (int)(0)) {
                if ((int)((u32)(FIELD(u32, FIELD(u32, (int)((&g_0095b574_0)->f_0->f_80) + 851968, 4044) + 21216, 2012)) & 0x2) != (int)(0)) {
                    if ((u32)((&a0->f_9e8)) < (u32)((&a0->f_ce8))) {
                        if ((int)(((u32*)(&a0->f_9e8))[0]) != (int)(0)) {
                            v1 = (u32)(((u32*)(&a0->f_9e8))[0]);
                            v2 = (int)(0);
                            v3 = (void*)((&a0->f_9e8));
                            for (;;) {
                                if ((u32)((&a0->f_ce8)) <= (u32)((char*)v3 + 24)) {
                                    v2 = (int)(v2 + 1);
                                    v3 = (void*)((char*)v3 + 24);
                                    break;
                                }
                                v1 = (u32)(FIELD(u32, (char*)v3 + 24, 0));
                                v2 = (int)(v2 + 1);
                                v3 = (void*)((char*)v3 + 24);
                                if ((int)(v1) == (int)(0)) {
                                    break;
                                }
                            }
                            fn_00bcc9f0((void*)((&a0->f_9e8)), (void*)(v2));
                            t4 = stub_00956b94((void*)(a0));
                            return (int)(t4);
                        }
                        fn_00bcc9f0((void*)((&a0->f_9e8)), (void*)(0));
                        t6 = stub_00956b94((void*)(a0));
                        return (int)(t6);
                    } else {
                        fn_00bcc9f0((void*)((&a0->f_9e8)), (void*)(0));
                        t8 = stub_00956b94((void*)(a0));
                        return (int)(t8);
                    }
                }
            }
        }
        t9 = stub_00956b94((void*)(a0));
        return (int)(t9);
    }
    t10 = fn_00bcc620((void*)(v0));
    t11 = fn_00bcca00((void*)(t10));
    if ((int)(v0->f_4) != (int)(0)) {
        v0->f_4->f_0 = (u32)(t11);
    }
    return (int)(t11);
}

}
