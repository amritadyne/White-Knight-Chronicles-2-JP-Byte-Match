#include "wkc2.h"
extern "C" { char* fn_00bc56c0(char*, const char*); char* fn_00bc31f0(char*, const char*); }
extern "C" int fn_00728e18(void*, char* s, char** o, char* d) { u16 n = 0; __typeof__(fn_00bc56c0(s, d)) x_0 = fn_00bc56c0(s, d); char* p = x_0; while (p) { fn_00bc31f0(o[n], p); n++; p = fn_00bc56c0(0, d); if (n == 5) break;} return n;}
