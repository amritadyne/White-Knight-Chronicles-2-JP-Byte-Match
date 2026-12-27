#include "wkc2.h"
struct X_006576d8 { int a; char c[32]; char d[541]; char e;  };
extern "C" int fn_006576d8(X_006576d8* a) { __builtin_memcpy(a->c, "CMenu_MainMenu_OnlineStatusInput", 32); char* q = a->c; q[31] = 0; a->e = 0; return 1; }
