#include "wkc2.h"

struct draw { char pad_0[404]; void* f_194; char pad_198[80]; float f_1e8; };
struct item { char pad_0[11]; u8 f_b; };
struct names { char pad_0[44]; u32 f_2c; };
struct menu {
    char pad_0[36];
    void* f_24;
    u32 f_28;
    char pad_2c[14];
    u16 f_3a;
    char pad_3c[1344];
    void* f_57c;
    char pad_580[60];
    u32 f_5bc;
    bool b31 : 1, b30 : 1, b29 : 1, b28 : 1, b27 : 1, b26 : 1;
    u32 b0 : 26;
    u16 f_5c4;
    u16 f_5c6;
    u8 f_5c8;
    u8 f_5c9;
    char pad_5ca[2];
    u32 f_5cc[4];
    char pad_5dc[36];
    int f_600;
    short f_604;
    short f_606;
};
extern float g_0086cda8_0;
extern char g_0086cda8_2[];
extern short g_0086cda8_3;
extern float g_0086cda8_4;
extern names g_0086cda8_5;
extern "C" {
bool fn_0083d844(void*);
bool fn_0083d880(void*);
bool fn_0083e5e8(void*, u8, u32);
void* fn_0083f810(void*, u32);
void fn_0083faa8(void*, void*, int);
void fn_0083fb54(void*, void*);
bool fn_00841d50(void*, u8);
static void __attribute__((noinline)) stub_0086b034(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_0086b3ec(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static int __attribute__((noinline)) stub_0086b430(void* p0) { int r; __asm__ volatile ("" : "=r"(r) : "r"(p0)); return r; }
static item* __attribute__((noinline)) stub_0086b7b0(u16 p0, u32 p1) { item* r; __asm__ volatile ("" : "=r"(r) : "r"(p0), "r"(p1)); return r; }
static void __attribute__((noinline)) stub_0086c4b4(void* p0, int p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_0086c604(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
int fn_00a78380(float);
void fn_00bc8110(void*, void*, u32, int, bool);
bool fn_00bc8150(void*, void*, u32);
void fn_00bc8640(void*, void*, void*, float, float, int);
void* fn_00bc86f0(void*, const char*, int, int, int, int);
void fn_00bc87b0(void*, void*, void*, short, short);
bool fn_00bc8990(void*, void*, void*);
float fn_00bc89c0(int*, float, int, float);
bool fn_00bc8c60(void*, void*);
int fn_0086cda8(menu* p, int a1, draw* d) {
    void* v = d->f_194;
    char* dd = (char*)d;
    if (fn_00bc8c60(d, p)) {
        stub_0086c604(p);
        stub_0086b3ec(p, 1);
        fn_00bc8640(dd, v, p->f_57c, 1.0f, g_0086cda8_0, 1);
        void* m = p->f_24;
        fn_0083fb54(m, fn_00bc86f0(g_0086cda8_2, "sm_help49", 0, -1, 0, 0));
    }
    if (fn_00bc8990(d, v, p->f_57c)) {
        p->f_600 = 0;
    } else {
        float t = fn_00bc89c0(&p->f_600, g_0086cda8_4, g_0086cda8_3, d->f_1e8);
        void* o = p->f_57c;
        int x = fn_00a78380((float)(p->f_604 - 28) - t);
        int y = fn_00a78380((float)(p->f_606 - 28) - t);
        fn_00bc87b0(d, v, o, x, y);
    }
    if (p->f_5c9) {
        for (int i = 0; i < 4; i++) p->f_5c9 = !fn_0083e5e8(p->f_24, i, p->f_5cc[i]);
        stub_0086b034(p);
        stub_0086b430(p);
    }
    if (p->b27) {
        item* e = stub_0086b7b0(p->f_5c4, p->f_28);
        if (e) p->b27 = !fn_00841d50(p->f_24, e->f_b);
        u8 q = p->f_5c8; bool c = p->f_5c6 != p->f_5c4 || q != 0;
        fn_00bc8110(dd, v, 757, 1, !p->b30 && c);
        fn_00bc8110(dd, v, 756, 1, p->b30 && c);
        fn_00bc8110(dd, v, 755, 1, !c);
    }
    if (p->b26) {
        if (fn_0083d844(p->f_24)) {
            p->b26 = 0;
            if (fn_0083d880(p->f_24)) return 4;
            if (p->b30) {
                fn_00bc8110(dd, v, 757, 1, false);
                fn_00bc8110(dd, v, 756, 1, true);
            } else {
                fn_00bc8110(dd, v, p->f_5bc, 1, true);
            }
            stub_0086b3ec(p, 1);
            fn_00bc8640(dd, v, p->f_57c, 1.0f, g_0086cda8_0, 1);
        }
    }
    if (p->b28 && !p->b30) {
        if (!fn_00bc8150(dd, v, p->f_5bc)) {
            p->b29 = p->f_3a == 4;
            if (!p->b29) return 4;
            void* m = p->f_24;
            fn_0083faa8(m, fn_0083f810(m, g_0086cda8_5.f_2c), 0);
            p->b28 = 0;
            stub_0086c4b4(p, 1);
            stub_0086b3ec(p, 0);
        }
    }
    return 3;
}
}
