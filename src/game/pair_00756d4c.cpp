#include "wkc2.h"
extern "C" void* fn_00bc2f10(void*, const void*, int) __attribute__((nothrow)); extern "C" void* fn_00bc80a0(void*, int, u32) __attribute__((nothrow)); extern "C" void* fn_00bc2f30(void*, int, u32) __attribute__((nothrow)); extern "C" void fn_00046278(void*) __attribute__((nothrow));
struct Cb { u8 n[31]; u8 z; Cb() {} virtual ~Cb() {} virtual void k(); void nm(const char* s) { fn_00bc2f10(n, s, 32); z = 0; } };
struct D_00756d4c : Cb { signed char g[176]; u8 a; char g1[27]; char m0[128]; signed char g2[38784]; char m1[128]; char g3[17]; bool b; s16 c; char g4[6]; char q0[2][128]; char q1[2][128]; char q2[2][128]; char q3[2][512]; u32 v[2]; int d; D_00756d4c(); virtual ~D_00756d4c(); virtual void k(); };
extern void* g_0150a36c;
D_00756d4c::D_00756d4c() { nm("CMenu_GeoNet_EditDiary"); a = 0; g_0150a36c = this; fn_00bc2f30(m1, 0, 128); fn_00bc2f30(m0, 0, 128); for (int i = 0; 2 > i; i++) { fn_00bc2f30(q0[i], 0, 128); fn_00bc2f30(q1[i], 0, 128); fn_00bc2f30(q2[i], 0, 128); fn_00bc2f30(q3[i], 0, 512); v[i] = 0; } b = 0; c = 0; d = 0;}
