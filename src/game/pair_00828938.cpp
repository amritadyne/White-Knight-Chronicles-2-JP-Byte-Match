#include "wkc2.h"
extern "C" void fn_00bc8370(void*, void*, void*, void*, u16, u16); 
extern "C" void fn_00828938(void* a, void* b, void* c, void* d, s16 k) { if (a) fn_00bc8370(a, b, c, d, (k % 25) * 30, (k / 25) * 30); }
