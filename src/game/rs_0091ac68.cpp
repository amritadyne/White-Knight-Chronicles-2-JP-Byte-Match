#include "wkc2.h"

struct size_table { u32 f_0; float f_4, f_8; };
struct text_ids { u32 f_0; u32 f_4; u32 f_8; u32 f_c; u32 f_10[2]; u32 f_18[2]; };
struct cell { u16 f_0; short f_2; };
struct rect { int x, y, w, h; };
struct draw { char pad_0[404]; void* f_194; };
struct panel {
    virtual void v0();
    virtual void v1();
    virtual void v2();
    virtual void v3();
    virtual void v4();
    virtual void v5();
    virtual void v6();
    virtual void v7();
    virtual void v8();
    virtual void v9();
    virtual void v10();
    virtual void v11();
    virtual void v12();
    virtual void v13();
    virtual void v14();
    virtual cell* vf15();
    char pad_4[32];
    void* f_24;
    u16 f_28; u16 f_2a;
    char pad_2c[72];
    u32 f_74; int f_78; int f_7c; float f_80; u32 f_84; int f_88; u8 f_8c; char pad_8d[3]; u32 f_90; u32 f_94; u32 f_98;
};
extern size_table* g_0091ac68_0;
text_ids g_0091ac68_1;
extern "C" {
void fn_00bcbbe0(void*, void*, int, int, u16*, u16*);
void fn_00bcbae0(void*, rect*, u16, u16, short*, short*);
void fn_00bc89b0(void*, void*, int, int, int);
void fn_00bc8110(void*, void*, u32, int, int);
void fn_00bc86b0(void*, void*, u32, short);
u32 fn_00bc8c70(void*, int, u32);
void* fn_008f5b1c(void*, u32);
u32 fn_008fdf9c(void*);
void fn_008f85f0(void*, void*);
void fn_00bc8660(void*, void*, u32, int, void*, int);
void fn_00bc8650(void*, void*, int, int, u32, int, int, int, int);
void fn_00bc8db0(void*, void*, int, int);
static void __attribute__((noinline)) stub_0091a0d4(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_00919f70(void* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_0091a970(void* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
int fn_0091ac68(panel* p, int a1, draw* d) {
    if (d == 0) return 2;
    void* v = d->f_194;
    p->f_8c = 0;
    p->f_80 = 0;
    p->f_94 = 0;
    p->f_74 = 0;
    stub_0091a0d4(p);
    short y;
    short x;
    u16 h;
    u16 w;
    fn_00bcbbe0(d, v, 316, 1, &w, &h);
    rect r;
    r.x = 0;
    r.y = 0;
    r.w = (short)g_0091ac68_0->f_4;
    r.h = (short)g_0091ac68_0->f_8;
    fn_00bcbae0(d, &r, w, h, &x, &y);
    fn_00bc89b0(d, v, 315, x, y);
    for (s64 i = 0; i < 2; i++) {
        fn_00bc8110(d, v, p->f_7c + i, 1, 1);
        fn_00bc86b0(d, v, p->f_7c + i, (short)(i * 32));
    }
    fn_00bc8110(d, v, fn_00bc8c70(d, 31, p->f_90), 1, 1);
    fn_00bc8110(d, v, p->f_78, 1, 0);
    fn_00bc8110(d, v, 315, 1, 1);
    fn_00bc8110(d, v, 324, 1, 0);
    fn_00bc8660(d, v, 321, 0, fn_008f5b1c(p->f_24, g_0091ac68_1.f_c), 0x10000200);
    const u32* ids;
    if (p->f_88 != 4) {
        ids = g_0091ac68_1.f_18;
        fn_00bc8660(d, v, 317, 0, fn_008f5b1c(p->f_24, g_0091ac68_1.f_8), 0x10000200);
        p->f_2a = 1;
    } else {
        ids = g_0091ac68_1.f_10;
        fn_00bc8660(d, v, 317, 0, fn_008f5b1c(p->f_24, g_0091ac68_1.f_4), 0x10000200);
    }
    for (s64 i = 0; i < 2; i++) {
        u32 t = fn_00bc8c70(d, 325, p->f_90);
        fn_00bc8660(d, v, t + i, 0, fn_008f5b1c(p->f_24, ids[i]), 0x10000200);
    }
    fn_00bc8650(d, v, 322, 9, p->f_98, -4, 0, 0, 0);
    cell* c = p->vf15();
    stub_00919f70(p, d, c->f_2);
    stub_0091a970(p, d, c->f_2);
    fn_00bc8110(d, v, 316, 2, 1);
    fn_00bc8db0(d, v, 316, 1);
    void* m = p->f_24;
    fn_008f85f0(m, fn_008f5b1c(m, fn_008fdf9c(m)));
    return 2;
}
}
