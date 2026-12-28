#include "wkc2.h"
extern "C" { char* strncpy(char*, const char*, __SIZE_TYPE__) __asm__("fn_00bc2f10"); void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30"); extern void* g_007196e8_g[]; }
struct Cm_007196e8 { char n[31]; u8 z; Cm_007196e8() {} virtual ~Cm_007196e8() {} virtual void vk(); void nm(const char* s) { strncpy(n, s, 32); z = 0; } };
extern "C" { static void __attribute__((noinline)) stub_00718814(void* p) { __asm__ volatile ("" : : "r"(p)); } }
struct D_007196e8 : Cm_007196e8 { char p0_[184]; bool a; char p1_[12]; bool b; char p2_[2]; u16 c; char p3_[1730]; char t[256]; char u[36864]; char p4_[4232]; char v[1800]; char w[584]; char p5_[18]; bool d; bool e; char p6_[13]; bool f; bool g; char p7_[5]; char x[128]; u16 h; bool i; D_007196e8(); };
D_007196e8::D_007196e8() { nm("CMenu_GeoNet_Mail_MakeMail"); a = 0; c = 0; b = 0; stub_00718814(this); memset(w, 0, 584); memset(v, 0, 1800); g_007196e8_g[10] = this; d = 0; e = 0; f = 0; memset(t, 0, 256); memset(u, 0, 36864); g = 0; memset(x, 0, 128); h = 0; i = 0; }
