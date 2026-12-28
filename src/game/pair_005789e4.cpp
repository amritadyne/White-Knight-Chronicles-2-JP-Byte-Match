#include "wkc2.h"
extern "C" struct H { char p[20]; u32* t[12]; u8 n; }; struct S { H* h; }; extern "C" { s64 fn_005789e4(S* s, u32* o) { H* h = s->h; int he1_ = h->n; u8 n = he1_; int k = 0; for (int i = 0; i < n; i++, k += 4) *(u32*)((char*)o + k) = **(u32**)((char*)h + k + 20); return (s64)(n); } } 
