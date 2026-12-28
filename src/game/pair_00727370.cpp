#include "wkc2.h"
extern "C" char* strncpy(char*, const char*, __SIZE_TYPE__) __asm__("fn_00bc2f10");
struct Cm_00727370 { char n[31]; u8 z; Cm_00727370() {} virtual ~Cm_00727370() {} virtual void k(); void nm(const char* s) { strncpy(n, s, 32); z = 0; } };
struct P_00727370 { u64 a, b; P_00727370() {} void c() { a = 0; b = 0; } }; struct D_00727370 : Cm_00727370 { char p[96]; bool f; char q[1192]; P_00727370 x; D_00727370(); };
D_00727370::D_00727370() { nm("CMenu_GeoNet_Mail_RegistFriend"); f = 0; x.c(); }
