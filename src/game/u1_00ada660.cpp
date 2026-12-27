extern "C" void stub_any();
#include "wkc2.h"
extern "C" int fn_00bcdc20(char*, u32, const char*, ...);
struct T_00ada660 { char z[746]; char root[256]; };
char* f_00ada660(T_00ada660* t, const char* p, char* o) { int n = fn_00bcdc20(o, 256, "%s", t->root); if (n > 0 && o[n - 1] != '/') { o[n++] = '/'; o[n] = 0; } while (*p == '/') p++; n += fn_00bcdc20(o + n, 256, "%s", p); while (n > 1 && o[n - 1] == '/') o[--n] = 0; return o; }
// as ._Z10f_00ada660P10T_00ada660PKcPc 00ada660
