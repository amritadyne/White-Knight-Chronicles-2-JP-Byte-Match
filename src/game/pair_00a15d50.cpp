#include "wkc2.h"
struct SA { u8 len, fam; u16 port; u32 ad; char z[8]; }; static inline void clr(char* c) { __builtin_memset(c, 0, 16); } struct IA { u32 v; IA(u32 x) : v(x) { } }; struct AD { int z; int port; u32 ad; }; extern "C" int fn_01058488(int, void*, int); extern "C" void* fn_00a16758();
extern "C" void* fn_00a15d50(int h, AD* d) { SA a; clr((char*)&a); a.fam = 2; IA x(d->ad); *(IA*)&a.ad = x; a.port = d->port; if (fn_01058488(h, &a, 16) == 0) return 0; return fn_00a16758(); }
