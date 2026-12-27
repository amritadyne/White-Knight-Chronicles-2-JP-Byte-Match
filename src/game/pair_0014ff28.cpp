#include "wkc2.h"
struct T { char p[236]; int id; }; struct E { int k; void (*f)(void*, int, T*); };
extern "C" E g_01420fd4[]; 
extern "C" void fn_0014ff28(int id, void* a, int k, int n, T* t) { if (t->id == id) for (E* e = g_01420fd4; e->f; e++) if (e->k == k) { e->f(a, n, t); return; } }
