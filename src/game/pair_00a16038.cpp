#include "wkc2.h"
struct C16 { char c[16]; C16() { __builtin_memset(c, 0, 16); } }; struct SA { u8 len, fam; u16 port; u32 ad; char z[8]; }; static inline void clr(char* c) { __builtin_memset(c, 0, 16); } extern "C" int fn_01058588(int, void*, int); extern "C" void* fn_00a16758(); 
extern "C" void* fn_00a16038(int h, u32 ad, u16 port) { SA a; clr((char*)&a); a.fam = 2; a.ad = ad; a.port = port; if (fn_01058588(h, &a, 16) == 0) return 0; return fn_00a16758(); }
