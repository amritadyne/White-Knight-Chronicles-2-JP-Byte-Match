#include "wkc2.h"
typedef long long s64; struct Ls { Ls *n, *p; }; struct Cb { char z[4]; void (*m_4)(void*); char z1[16]; void (*m_24)(void*, int); void (*m_28)(void*, int*, int*); };
struct Sn { Ls l; int m_8; u32 m_12; char z0[2]; s16 m_18; int m_20; char z9[10]; s16 m_34; char z1[24]; char m_60[228]; u8 m_288, m_289; char z2[3]; u8 m_293; char z22[2]; Cb* m_296; int m_300; int m_304; char z3[232]; int m_540; s64 m_544; float m_552, m_556, m_560; };
extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00a92520(); void fn_00a91634(); u32 fn_00a9844c(int); float fn_00a98418(int); float fn_00a983e4(int); float fn_00a983b0(int); void fn_00a7a920(int); int fn_00a7af6c(u32, int, u32); void fn_00a79f8c(int, int, int); void fn_00a94c20(int); }
struct Sg { int m_0; Ls m_4; int m_12; int m_16; Ls m_20; int m_28, m_32; char* m_36; int m_40; int m_44, m_48; struct { int a, b; } m_52[32]; };
struct Se { int a, b; char z[248]; int c, d; };
Sg g_01538b14_;
extern "C" { void fn_00bc80a0(void*, int, u32); void fn_00aa5bb0(u32, const char*, int*, int); int fn_00aa6780(int, int); void fn_00aa4abc(Ls*, char*, int, int); }
int f(u32 cfg) { fn_00bc80a0(&g_01538b14_, 0, 700); int n; fn_00aa5bb0(cfg, "sgx-snd-nslot", &n, 128); g_01538b14_.m_44 = 4096; g_01538b14_.m_48 = 4096; for (int i = 0; i < 32; i++) { Se* e = (Se*)&g_01538b14_.m_52[i]; e->a = 4096; e->b = 4096; e->c = 0; e->d = n - 1; } g_01538b14_.m_40 = n; int p = fn_00aa6780(n * 576, 1); g_01538b14_.m_36 = (char*)p; if (!p) return 0; g_01538b14_.m_4.p = &g_01538b14_.m_4; g_01538b14_.m_4.n = &g_01538b14_.m_4; g_01538b14_.m_12 = -1; g_01538b14_.m_16 = 0; g_01538b14_.m_20.n = &g_01538b14_.m_20; g_01538b14_.m_20.p = &g_01538b14_.m_20; g_01538b14_.m_28 = -1; g_01538b14_.m_32 = 0; fn_00aa4abc(&g_01538b14_.m_20, (char*)p, g_01538b14_.m_40, 576); g_01538b14_.m_0 = 1; return 1; }
// as ._Z1fj 00aa0cf8
