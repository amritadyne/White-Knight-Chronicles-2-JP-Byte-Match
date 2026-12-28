#include "wkc2.h"
extern "C" char* strncpy(char*, const char*, __SIZE_TYPE__) __asm__("fn_00bc2f10");
struct Cm_0078e8b4 { char n[31]; u8 z; Cm_0078e8b4() {} virtual ~Cm_0078e8b4() {} virtual void k(); void nm(const char* s) { strncpy(n, s, 32); z = 0; } };
struct D_0078e8b4 : Cm_0078e8b4 { char p[356]; bool a; bool b; char q[10]; bool c; char q2[13]; u16 d; char r[62678]; u16 e; u16 f; u16 g; D_0078e8b4(); };
D_0078e8b4::D_0078e8b4() { nm("CMenu_GeoNet_GuildHome"); a = 0; d = 0; b = 0; f = 0; e = 1; g = 0; c = 0; }
