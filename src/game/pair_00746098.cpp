#include "wkc2.h"
extern "C" { char* strncpy(char*, const char*, __SIZE_TYPE__) __asm__("fn_00bc2f10"); void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30"); extern void* g_00746098_g[]; }
struct Cm_00746098 { char n[31]; u8 z; Cm_00746098() {} virtual ~Cm_00746098() {} virtual void vk(); void nm(const char* s) { strncpy(n, s, 32); z = 0; } };
struct D_00746098 : Cm_00746098 { char p0_[428]; bool a; char p1_[3398]; char t[36864]; char u[2048]; char v[128]; char p2_[3843]; u16 b; char p3_[31]; bool c; u16 d; u16 e; char p4_[10]; bool f; char p5_[5]; char w[128]; char x[128]; char y[128]; char p6_[4]; u32 g; D_00746098(); };
D_00746098::D_00746098() { nm("CMenu_GeoNet_Adventure_Diary"); g_00746098_g[4] = this; b = 1; a = 0; d = 0; e = 0; c = 0; f = 0; memset(t, 0, 36864); memset(u, 0, 2048); memset(v, 0, 128); memset(w, 0, 128); memset(x, 0, 128); memset(y, 0, 128); g = 0; }
