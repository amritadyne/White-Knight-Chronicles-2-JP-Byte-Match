// flags: -O2
#include "wkc2.h"
extern "C" void stub_any();
extern "C" void* fn_00bc80a0(void*, int, u32);
struct T { u32 ty, v, n; u16 a, b, c, d, e; u32 data[1]; void f(u32, u32, u32); };
#define TRAP __asm__ volatile("tw 31,1,1")
void f(T* t, u8 ty, u8 n, u32 v) { u32 h__ = (u32)t; ((T*)h__)->ty = ty; if (n > 8) TRAP; ((T*)h__)->n = n; ((T*)h__)->v = v; ((T*)h__)->c = 0; ((T*)h__)->d = 0; ((T*)h__)->e = 0; ((T*)h__)->a = 0; switch (ty) { case 1: ((T*)h__)->a = 12; ((T*)h__)->b = 1; break; case 3: ((T*)h__)->c = 0; ((T*)h__)->d = 12; ((T*)h__)->a = 20; ((T*)h__)->b = 2; break; case 7: ((T*)h__)->c = 0; ((T*)h__)->a = 36; ((T*)h__)->d = 12; ((T*)h__)->e = 20; ((T*)h__)->b = 3; break; } fn_00bc80a0(((T*)h__)->data, 0, ((T*)h__)->n * ((T*)h__)->a); }
// as ._Z1fP1Tjjj 00b007cc
