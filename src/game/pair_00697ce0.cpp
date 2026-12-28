#include "wkc2.h" struct W_0; 
struct W_0 { char p[404]; void* h; }; struct W : W_0 { }; struct S { char p[40]; u32 x:12; bool f:1; u32 y:19; u32 z; u32 k; char q[92]; u16 a; }; extern "C" { void fn_0004dc64(W_0*, void*, int, int, u16); void fn_00053060(W_0*, void*, u32); }
extern "C" {
extern "C" void fn_00697ce0(S* s, W* w) { if (!w) return; void* h = w->h; W_0* w_b = w; if (!s->f) return; if (s->a) { fn_0004dc64(w_b, h, 119, 2, s->a); fn_0004dc64(w_b, h, 101, 2, s->a); } for (s64 i = 0; i < 7; i++) fn_00053060(w_b, h, s->k + i); s->f = 0; }
}
