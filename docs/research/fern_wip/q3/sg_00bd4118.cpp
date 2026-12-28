// Forwards to a library call, two bytes into the buffer.
#include "wkc2.h"
extern "C" void fn_01056584(u32 a, void* p, u32 n, u32 r6, u16 r7, u32 r8, u16 r9, u32 r10, u32 s0, u16 s1, int s2);
extern "C" void fn_00bd4118(void* a, char* p, u32 n, u32 r6, u32 r7, u32 r8, u32 r9, u32 r10, u32 s0, u16 s1) { fn_01056584(*(u32*)((char*)a + 11980), p + 2, n - 2, r6, r7, r8, r9, r10, s0, s1, 1); }
