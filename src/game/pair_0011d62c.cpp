#include "wkc2.h"
struct S; typedef void (S::*F)(); struct R { u32 a; F f; }; extern "C" R g_0011d62c_0[]; struct S { char p[564]; signed char r; char q; u16 st; };
extern "C" {
extern "C" int fn_0011d62c(S* s) { (s->*g_0011d62c_0[(short)s->st].f)(); return s->r; }
}
