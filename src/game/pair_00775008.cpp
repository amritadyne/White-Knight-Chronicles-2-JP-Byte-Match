#include "wkc2.h"
extern "C" { char* strncpy(char*, const char*, __SIZE_TYPE__) __asm__("fn_00bc2f10"); void* memset(void*, int, __SIZE_TYPE__) __asm__("fn_00bc2f30"); extern void* g_00775008_g[]; }
struct Cm_00775008 { char n[31]; u8 z; Cm_00775008() {} virtual ~Cm_00775008() {} virtual void vk(); void nm(const char* s) { strncpy(n, s, 32); z = 0; } };
struct D_00775008 : Cm_00775008 { char p0_[828]; bool a; char p1_[96075]; u16 b; char t[36864]; char u[2048]; char v[128]; char p2_[8322]; u16 c; char p3_[37]; bool d; u16 e, f; char p4_[9]; bool g; char p5_[14]; u16 h; char p6_[103732]; u16 i; char p7_[2]; u16 j; D_00775008(); };
D_00775008::D_00775008() { nm("CMenu_GeoNet_BBSTop"); c = 1; a = 0; i = 1; e = 0; g_00775008_g[10] = this; f = 0; j = 1; b = 0; d = 0; g = 0;memset(t, 0, 36864); memset(u, 0, 2048); memset(v, 0, 128); h = 1; }
