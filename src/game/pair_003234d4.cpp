#include "wkc2.h"

extern "C" {

int fn_00144074(void);
static int __attribute__((noinline)) stub_00320950(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
void __attribute__((noinline)) stub_00321304(void* p0, void* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
void __attribute__((noinline)) stub_003216a8(void* p0, void* p1, void* p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
void* fn_0049fc34(void*);
void* fn_0049ff98(void*);
void* fn_0049fba0(void*);
void* fn_0049ff18(void*);
void fn_005ca9e0(u32);

struct unk_003234d4_gm1dd8;
struct unk_003234d4_gm1dec;
struct unk_003234d4_gm1dd8_0;
struct unk_003234d4_gm1dec_0;
struct unk_003234d4_gm1dec_0_6c;
struct unk_003234d4_gm1dec_0_6c_8;
struct unk_003234d4_gm1dd8 {
    unk_003234d4_gm1dd8_0* f_0;
};
struct unk_003234d4_gm1dec {
    unk_003234d4_gm1dec_0* f_0;
};
struct unk_003234d4_gm1dd8_0 {
    char pad_0[136];
    u32 f_88;
};
struct unk_003234d4_gm1dec_0 {
    char pad_0[108];
    unk_003234d4_gm1dec_0_6c* f_6c;
    char pad_70[16];
    u32 f_80;
};
struct unk_003234d4_gm1dec_0_6c {
    char pad_0[8];
    unk_003234d4_gm1dec_0_6c_8* f_8;
};
struct unk_003234d4_gm1dec_0_6c_8 {
    char pad_0[128];
    u32 f_84;
};
extern unk_003234d4_gm1dec g_014a54b8;
extern unk_003234d4_gm1dd8 g_003234d4_1;
void fn_003234d4(void* a0, int a1) {
    void* t0;
    void* t1;
    void* t3;
    void* t4;
    int t7;
    int t8;
    void* v0;
    int v1;
    int v2;
    int v4;
    if (*(void**)&((&g_014a54b8)->f_0->f_6c->f_8->f_84) != 0) {
        v0 = (void*)((&g_014a54b8)->f_0->f_6c->f_8->f_84);
        t0 = fn_0049fba0((void*)(v0));
        t1 = fn_0049ff18((void*)(v0));
        stub_00321304((void*)(a0), (void*)(t1), (void*)(t0));
        t3 = fn_0049fc34((void*)(v0));
        t4 = fn_0049ff98((void*)(v0));
        stub_003216a8((void*)(a0), (void*)(t4), (void*)(t3));
        if ((int)(a1) != (int)(0)) {
            __typeof__(FIELD(u32, (int)((&g_014a54b8)->f_0->f_80) + 851968, 4044)) c0_ = FIELD(u32, (int)((&g_014a54b8)->f_0->f_80) + 851968, 4044);
            if (*(void**)&(c0_) != 0) {
                v1 = (int)(c0_ + 21216);
            } else {
                v1 = (int)(0);
            }
            t7 = stub_00320950((void*)(a0));
            if ((int)((u32)(t7) & 0xff) != (int)(0)) {
                if ((int)((u32)(FIELD(u32, v1, 2012)) & 0x2) == (int)(0)) {
                    return;
                }
                t8 = fn_00144074();
                return;
            }
            v2 = (int)((u32)(t7) & 0xff);
        } else {
            v2 = (int)(a0);
        }
        v4 = (int)(v2);
    } else {
        v4 = (int)((&g_014a54b8)->f_0->f_6c->f_8->f_84);
    }
}

}
