#include "wkc2.h"
struct Q { u32 f; inline void set(bool b) { if (b) f |= 1; else f &= ~1; } }; struct R { char p[136]; Q m; }; struct A { char p[8]; R* list; u32 n; };
extern "C" void fn_00198dd0(A* a, bool b) { Q* q = &a->list->m; u32 n = a->n; for (u32 i = 0; i < n; i++) { q->set(b); q = (Q*)((char*)q + 140); } }
