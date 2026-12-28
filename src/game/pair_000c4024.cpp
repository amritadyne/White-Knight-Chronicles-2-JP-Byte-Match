#include "wkc2.h"
template<class T, int O> struct FO { char z[O]; T f; };
#define FLD(T, p, o) (((FO<T, o>*)(p))->f)
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S;  struct S { char z0[8]; u16 a8; };
 
extern "C" {
int fn_00bc4660(int, u32, u32); void fn_00bc46d0(int);

extern "C" void fn_000c4024(S* s, int a1) { char* v0; LT v12; char* v13; v0 = (char*)((char*)s + (s->a8 * 132)) + 12; v12 = 0; v13 = (char*)((char*)s + (s->a8 * 132)) + 12;             for (; v12 < 32; v12++, v13 += 4) { if (((1 << v12) & FLD(u32, v0, 128)) == 0) {  } else { fn_00bc4660(a1, v12, FIELD(u32, v13, 0)); } } fn_00bc46d0(a1); s->a8 = u16(s->a8 + 1); }
}
