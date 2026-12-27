#include "wkc2.h"
#include "wkc2.h"
struct S; struct Hh; struct P44; struct Th; struct Y8;
struct G1 { char z[8]; Y8* y; };
struct A { char p0[108]; G1* g; char p1[16]; S* s; Hh* h; char p2[8]; P44* m; char p3[20]; Th* th; };
extern A* g_014a54b8;
struct Y8 { char p0[284]; void* l; };
struct T { int z[2]; u8 on; }; struct A4 { char z[104]; u32 k; }; struct B { char z[40]; u32 k; }; extern "C" { T* fn_0054bf80(); u8 fn_0054bb74(); void fn_0054fc20(); A4* fn_003f4c58(void*); B* fn_005a611c(); void* fn_0054bb68(); int fn_00bc7310(void*); }
extern "C" void fn_005b4948() { T* t = fn_0054bf80(); if (!t->on) return; t->on = 0; if (fn_0054bb74()) { A4* a = fn_003f4c58(g_014a54b8->g->y->l); B* b = fn_005a611c(); if (fn_00bc7310(fn_0054bb68()) == 0) b->k = a->k; } fn_0054fc20(); }
