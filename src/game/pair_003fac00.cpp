#include "wkc2.h"
static int ta[20];
extern "C" s16 fn_003fac00(int k) { const int* p = ta; for (int i = 0; *p; p++, i++) if (*p == k) return i; return -1; }
