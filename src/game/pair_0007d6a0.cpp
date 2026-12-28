#include "wkc2.h"
extern "C" void fn_00bda8a0(void*, void*); 
extern "C" {
extern "C" void fn_0007d6a0(u32 a, u32 n) { u32 b = a + n - 1; while (a < b) { fn_00bda8a0((void*)a, (void*)b); a++; b--; } }
}
