#include "wkc2.h"
struct Q { u32 f; inline void set(bool b) { if (b) f |= 16; else f &= ~16; } }; struct R { char p[136]; Q m; inline void set(bool b) { m.set(b); } }; struct A { char p[8]; R* list; u32 n; };
extern "C" void fn_00198f90(A* a, bool b) { Q* q = &a->list->m; u32 n = a->n; for (u32 i = 0; i < n; i++) { q->set(b); q = (Q*)((char*)q + 140); } }
