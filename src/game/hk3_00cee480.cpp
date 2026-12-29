#include "wkc2.h"
extern "C" void fn_00cf1fbc(void*, void*, int, const char*);
struct T_00cee480; struct S_00cee480 { static T_00cee480* s; };
struct N_00cee480 { void* (*f)(); N_00cee480* n; void** b; static N_00cee480* head; N_00cee480(void** x, void* (*a)()) { f = a; b = x; n = head; head = this; } };
struct B_00cee480 { virtual ~B_00cee480() {} };
struct R1_00cee480 : B_00cee480 { u16 a, b; virtual ~R1_00cee480() {} };
struct R2_00cee480 : R1_00cee480 { virtual ~R2_00cee480() {} };
struct D_00cee480 : R2_00cee480 { const char* c; void* d; int e, g; virtual ~D_00cee480() {} D_00cee480(void* l, int k, const char* v); };
extern void* g_013557f4;
T_00cee480* create_00cee480();
D_00cee480 g_01579058(&g_013557f4, -1, "Havok-6.6.0-r1");
T_00cee480* S_00cee480::s;
N_00cee480 n_00cee480((void**)&S_00cee480::s, (void*(*)())create_00cee480);
// as ._Z41__static_initialization_and_destruction_0ii 00cee480
