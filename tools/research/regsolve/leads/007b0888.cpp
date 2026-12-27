#include "wkc2.h"
#include <altivec.h>

extern "C" {

u32 fn_00048e64(void*, int, int);
void* fn_0004ccf0(void*, void*, int);
void fn_0004cf10(void*, void*, u32, u32, int);
void fn_0004dc64(void*, void*, u32, int, int);
int fn_0004dd20(void*, void*, int, int);
void fn_0004dfc8(void*, void*, u32, int, bool);
void fn_0004e444(void*, void*, u32, int);
void fn_0004e738(void*, void*, u32, short);
void fn_0004e784(void*, void*, u32, short);
int fn_0004e7d0(void*, void*, int);
int fn_0004e818(void*, void*, int);
int fn_0004eb80(void*, void*, int, int, int, int);
int fn_0004ee0c(void*, void*, u32, int, void*, int);
void fn_0004f634(void*, void*, u32, int, int);
int fn_0004f718(void*, void*, int, u32);
void fn_0004fe48(void*, void*, u32);
void fn_0004fe94(void*, void*, u32, float);
int fn_00077d04(void*, void*, int);
int fn_006aba48(void*);
void fn_006ac760(void*, void*, void*, u32);
void* fn_006ae4f0(void*, u32);
bool fn_006bd0fc(void*, u16);
void* fn_006bd150(void*, u16);
void fn_006cef24(void*, int, void*);
static void __attribute__((noinline)) stub_007ad494(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_007ad6a4(void* p0, void* p1, float p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_007ad714(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_007ad7fc(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_007ad9e0(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_007ada94(void* p0) { __asm__ volatile ("" : : "r"(p0)); }
static void __attribute__((noinline)) stub_007af394(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
static void __attribute__((noinline)) stub_007aff00(void* p0, void* p1, int p2) { __asm__ volatile ("" : : "r"(p0), "r"(p1), "r"(p2)); }
static void __attribute__((noinline)) stub_007b04d8(void* p0, void* p1) { __asm__ volatile ("" : : "r"(p0), "r"(p1)); }
int fn_00bc2f30(void*, int, int);

struct unk_007b0888_g69a4;
struct unk_007b0888_a0_24;
struct unk_007b0888_g69a4 {
    char pad_0[68];
    u32 f_44;
    char pad_48[8];
    u32 f_50;
    char pad_54[4];
    u32 f_58;
    char pad_5c[4];
    u32 f_60[2];
    u32 f_68;
    char pad_6c[4];
    u32 f_70;
    u32 f_74;
    char pad_78[8];
    u32 f_80;
};
struct unk_007b0888_a0_24 {
    char pad_0[14716];
    u32 f_397c;
};
struct pair510 { vec a, b; void clear() { b = (vector float){0, 0, 0, 0}; a = (vector float){0, 0, 0, 0}; } };
struct unk_007b0888_a0 {
    char pad_0[36];
    unk_007b0888_a0_24* f_24;
    char pad_28[536];
    u32 f_240;
    u32 f_244;
    u32 f_248;
    u32 f_24c;
    u32 f_250;
    u32 f_254;
    u16 f_258;
    u16 f_25a;
    u8 f_25c;
    char pad_25d[3];
    float f_260;
    char pad_264[4];
    u32 f_268;
    u32 f_26c;
    char f_270[128];
    char f_2f0[512];
    u16 f_4f0;
    u16 f_4f2;
    u16 f_4f4;
    u16 f_4f6;
    u8 f_4f8;
    char pad_4f9[3];
    float f_4fc;
    u16 f_500;
    u16 f_502;
    u8 f_504;
    u8 f_505;
    u8 f_506;
    u8 f_507;
    char pad_508[8];
    vec f_510[3];
    float f_540;
};
struct unk_007b0888_a2 {
    char pad_0[404];
    u32 f_194;
};
unk_007b0888_g69a4 g_007b0888_0;
static inline vector float zero() { return (vector float){0, 0, 0, 0}; }
static inline void clr(vec* p) { p[1] = (vector float){0, 0, 0, 0}; p[0] = (vector float){0, 0, 0, 0}; }
static inline void set(vec* p) { *p = (vector float){0, 0, 0, 0}; }
static inline void clr2(vec* p, vec* q) { *q = (vector float){0, 0, 0, 0}; *p = (vector float){0, 0, 0, 0}; }
struct mb { char pad[1296]; char m[32]; };
int fn_007b0888(unk_007b0888_a0* a0, float f0, unk_007b0888_a2* d) {
    short row;
    short col;
    if (d == 0) return 0;
    void* v = (void*)d->f_194; void* dd = d;
    stub_007ad494(a0);
    a0->f_26c = 1;
    a0->f_240 = 0;
    a0->f_258 = 0;
    a0->f_25a = 0;
    a0->f_25c = 0;
    a0->f_260 = 0;
    a0->f_268 = 0;
    fn_00bc2f30(a0->f_270, 0, 128);
    fn_00bc2f30(a0->f_2f0, 0, 512);
    fn_00077d04(a0->f_2f0, fn_006ae4f0(a0->f_24, g_007b0888_0.f_50), 512);
    a0->f_4f2 = fn_0004dd20(dd, v, 2235, 1);
    a0->f_4f6 = -1;
    a0->f_4f8 = 0;
    a0->f_4fc = 0;
    a0->f_4f4 = 0;
    a0->f_500 = 0;
    for (u64 i = 0; i < 3; i++) a0->f_500 += fn_0004f718(dd, v, 2316, i);
    char* z = (char*)a0->f_510; *(vec*)z = (vector float){0, 0, 0, 0}; *(vec*)(z + 16) = (vector float){0, 0, 0, 0}; a0->f_502 = 0; 
    a0->f_540 = 0.0f;
    stub_007ada94(a0);
    stub_007ad7fc(a0);
    fn_0004dfc8(dd, v, 2151, 1, true);
    fn_0004fe48(dd, v, 2151);
    fn_0004fe94(dd, v, 2151, 0.0f);
    fn_0004fe48(dd, v, 756);
    fn_0004fe94(dd, v, 756, 0.0f);
    fn_0004dfc8(dd, v, 2200, 1, true);
    fn_0004dfc8(dd, v, 2196, 1, false);
    fn_0004dfc8(dd, v, 2223, 1, false);
    fn_0004dfc8(dd, v, 2234, 1, false);
    fn_0004dfc8(dd, v, 2253, 1, false);
    fn_0004dfc8(dd, v, 2272, 1, false);
    fn_0004dfc8(dd, v, 2160, 1, false);
    fn_0004dfc8(dd, v, 2328, 1, false);
    fn_0004dfc8(dd, v, 2303, 1, false);
    fn_0004dfc8(dd, v, 2197, 1, false);
    fn_0004dfc8(dd, v, 2275, 1, false);
    fn_0004dfc8(dd, v, 2289, 1, false);
    fn_006ac760(a0->f_24, dd, v, 2250);
    fn_006ac760(a0->f_24, dd, v, 2236);
    fn_0004fe94(dd, v, 2211, 0.0f);
    fn_0004e444(dd, v, a0->f_248, 456);
    fn_0004e444(dd, v, a0->f_248 + 1, 654);
    for (u8 i = 0; i < 2; i++) {
        fn_0004dfc8(dd, v, a0->f_248 + i, 1, true);
        fn_0004dc64(dd, v, i + fn_00048e64(dd, 2304, 880), 2, 170);
        fn_0004dc64(dd, v, fn_00048e64(dd, 2305, 880) + i, 2, 170);
        fn_0004dc64(dd, v, fn_00048e64(dd, 2306, 880) + i, 2, 170);
        fn_0004f634(dd, v, i + fn_00048e64(dd, 2307, 880), 0, 170);
    }
    fn_0004ee0c(dd, v, 2152, 0, fn_006ae4f0(a0->f_24, g_007b0888_0.f_44), 0x10000200);
    fn_0004eb80(dd, v, 2152, 0, 32, 32);
        row = 0;
        col = 0;
        for (int i = 0; i < 24; col++, i++) {
            if (col > 5) {
                col = 0;
                row++;
            }
            fn_0004dfc8(dd, v, i + a0->f_250, 1, true);
            u32 q = i + a0->f_250;
            fn_0004e738(dd, v, q, row * 96 + fn_0004e7d0(dd, v, 2275));
            q = i + a0->f_250;
            fn_0004e784(dd, v, q, col * 96 + fn_0004e818(dd, v, 2275));
            fn_006ac760(a0->f_24, dd, v, fn_00048e64(dd, 2416, 880) + i);
            fn_0004cf10(dd, v, fn_00048e64(dd, 2278, 880) + i, i, 1);
        }
    fn_0004cf10(dd, v, 2252, a0->f_4f4, 1);
    fn_0004cf10(dd, v, 2244, a0->f_4f4, 1);
    fn_0004ee0c(dd, v, 2203, 0, a0->f_270, 0x10000200);
    fn_0004ee0c(dd, v, 2237, 0, a0->f_2f0, 0x10000200);
    fn_0004ee0c(dd, v, 2281, 0, fn_006ae4f0(a0->f_24, g_007b0888_0.f_58), 0x10000200);
    for (short i = 0; i < 2; i++) {
        fn_0004e738(dd, v, a0->f_24c + i, i * 64);
        fn_0004dfc8(dd, v, a0->f_24c + i, 1, true);
        fn_0004ee0c(dd, v, fn_00048e64(dd, 2207, 880) + i, 0, fn_006ae4f0(a0->f_24, g_007b0888_0.f_60[i]), 0x10000200);
    }
    fn_0004ee0c(dd, v, 2210, 0, fn_006ae4f0(a0->f_24, g_007b0888_0.f_68), 0x10000200);
    fn_0004dfc8(dd, v, 2213, 1, false);
    fn_0004ee0c(dd, v, 2227, 0, fn_006ae4f0(a0->f_24, g_007b0888_0.f_70), 0x10000200);
    fn_0004ee0c(dd, v, 2230, 0, fn_006ae4f0(a0->f_24, g_007b0888_0.f_68), 0x10000200);
    fn_0004dfc8(dd, v, 2233, 1, false);
    fn_0004ee0c(dd, v, 2335, 0, fn_006ae4f0(a0->f_24, g_007b0888_0.f_74), 0x10000200);
    for (u32 i = 0; i < 6; i++) {
        fn_0004e738(dd, v, a0->f_254 + i, i * 32);
        fn_0004dfc8(dd, v, a0->f_254 + i, 1, true);
    }
    fn_0004ee0c(dd, v, 2270, 0, fn_006bd150(a0->f_24, a0->f_502), 0x10000200);
    fn_0004cf10(dd, v, 2271, !fn_006bd0fc(a0->f_24, a0->f_502), 1);
    fn_0004ee0c(dd, v, 2243, 0, fn_006bd150(a0->f_24, a0->f_502), 0x10000200);
    fn_0004cf10(dd, v, 2242, !fn_006bd0fc(a0->f_24, a0->f_502), 1);
    fn_0004ee0c(dd, v, 2264, 0, a0->f_270, 0x10000200);
    fn_0004ee0c(dd, v, 2269, 0, a0->f_2f0, 0x10000200);
    fn_0004ee0c(dd, v, 2254, 0, fn_006ae4f0(a0->f_24, g_007b0888_0.f_80), 0x10000200);
    fn_0004fe94(dd, v, a0->f_244, 0.0f);
    fn_0004dfc8(dd, v, fn_00048e64(dd, 102, 880), 1, true);
    fn_0004dfc8(dd, v, a0->f_244, 1, a0->f_24->f_397c == 46);
    stub_007ad714(a0, d);
    stub_007ad9e0(a0, d);
    stub_007b04d8(a0, d);
    stub_007af394(a0, d);
    stub_007aff00(a0, d, 1);
    a0->f_4f0 = fn_006aba48(a0->f_24);
    char* x9 = (char*)fn_0004ccf0(dd, v, 2329); fn_006cef24(a0->f_24, 1, x9 + 72);
    a0->f_504 = 1;
    a0->f_506 = 1;
    a0->f_505 = 0;
    a0->f_507 = 0;
    stub_007ad6a4(a0, d, f0);
    return 2;
}
}
