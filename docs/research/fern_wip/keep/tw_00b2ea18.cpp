#include "wkc2.h"
extern "C" { void fn_00b78b70(void*, void*); void fn_00b31fa8(void*); void fn_0105ad68(u32); void fn_00bcdc40(u32); }
extern void* g __asm__("lbl_01551ac4");
struct Bs { s8 x0; inline void x() { fn_00b31fa8(this); } };
struct T : Bs { int x_[7]; u32 h; bool b; char y[7]; int f44; u32 st; s8 z; void* p; };
struct T_tw : T {};
void f(T* t) { T_tw* t_q = (T_tw*)t; const T& t_r = *t; T* t_9 = t_q; if (2 == t_r.st) { if (t_r.h) { fn_0105ad68(t_9->h); if (!t_9->b) fn_00bcdc40(t_9->h); } } else if (t_9->st > 2) { if (t_9->p) { fn_00b78b70(g, t_9->p); fn_00b31fa8((t_9)); } } else if (t_9->st == 1) { if ((t_r.h && !t_9->b)) fn_00bcdc40(t_r.h); } else __asm__ volatile ("tw 31,1,1"); t_9->b = false; t_9->h = 0; t_9->f44 = 0; t_9->st = 0; }
