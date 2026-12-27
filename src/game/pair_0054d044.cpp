#include "wkc2.h"
extern "C" const char g_011dd368[]; extern "C" const char g_011dd370[]; extern "C" void fn_00bc3200(char*, const char*); 
extern "C" char* fn_0054d044(int v, char* o) { for (int i = 7; i >= 0; i--) fn_00bc3200(o, (v >> i) & 1 ? g_011dd368 : g_011dd370); return o; }
