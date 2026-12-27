#include "wkc2_ref.h"

struct X_0058ea54 { char p[12]; X_0058ea54() __asm__("fn_00556538"); X_0058ea54(const X_0058ea54&); ~X_0058ea54() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" { u8 fn_00557194(X_0058ea54*); u8 fn_005594e0(X_0058ea54*); int fn_00558c28(X_0058ea54*); u8 fn_00563c90(void*, X_0058ea54*, u16); void fn_004258c0(int*); void fn_00573cec(void*, u16); }
struct M1_0058ea54 { void* y; int a; void** p; int c[3]; int k; int d; X_0058ea54* x; };
extern "C" void fn_0058ea54(void*, M1_0058ea54** m) { M1_0058ea54* q = *m; X_0058ea54* e = q->x; void* t = *q->p; int k = q->k; void* y = q->y; if (e && fn_0055b318(e) && fn_00557194(e) && !fn_005594e0(e)) { u16 id = fn_00558c28(e); if (id) { X_0058ea54 x; if (fn_00563c90(t, &x, id)) { if (fn_00557194(&x)) { fn_004258c0(&k); fn_00573cec(y, id); } } } } }
// as .fn_0058ea54 0058ea54
