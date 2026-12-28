#include "wkc2.h"
extern "C" { int fn_00bc4ab0(); __SIZE_TYPE__ fn_00bc2f00(const char*); void fn_00bc3200(char*, const char*); void fn_000e776c(char* d, const char* s) { if (fn_00bc4ab0() != 5) { d[0] = 0; } else { __builtin_memcpy(d, "/dev_bdvd", 10); char* e = d + fn_00bc2f00(d); __builtin_memcpy(e, "/PS3_GAME/USRDIR/", 18); } fn_00bc3200(d, s); } }
