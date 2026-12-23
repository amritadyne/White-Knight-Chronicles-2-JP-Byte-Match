#include "wkc2_ref.h"

struct X { char p[12]; X() __asm__("fn_00556538"); X(const X&); ~X() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" { u8 fn_00557194(X*); u8 fn_005594e0(X*); int fn_00558c28(X*); u8 fn_00563c90(void*, X*, u16); void fn_004258c0(int*); void fn_00573cec(void*, u16); }
struct M1 { void* y; int a; void** p; int c[3]; int k; int d; X* x; };
extern "C" void fn_0058ea54(void*, M1** m) { M1* q = *m; X* e = q->x; void* t = *q->p; int k = q->k; void* y = q->y; if (e && fn_0055b318(e) && fn_00557194(e) && !fn_005594e0(e)) { u16 id = fn_00558c28(e); if (id) { X x; if (fn_00563c90(t, &x, id)) { if (fn_00557194(&x)) { fn_004258c0(&k); fn_00573cec(y, id); } } } } }
// as .fn_0058ea54 0058ea54
