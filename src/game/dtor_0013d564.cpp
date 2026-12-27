#include "wkc2_ref.h"

struct X_0013d564 { char p[12]; X_0013d564() __asm__("fn_00556538"); X_0013d564(const X_0013d564&); ~X_0013d564() __asm__("fn_00556554"); };
extern "C" u8 fn_0055b318(void*);
extern "C" { void* fn_00549058(); void* fn_003a18e8(void*, u8); X_0013d564 fn_005527ec(u32); void* fn_00034814(void*, int, void*, int); int fn_00559934(X_0013d564*); void fn_0054d0dc(void*, u16, void*); }
struct VV_0013d564 { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void v18(); virtual void* get(int); };
extern int S_n[];
struct T_0013d564 { char p[20]; void** q; int z; u32 k; };
extern "C" void fn_0013d564(T_0013d564* t, u8* o) { u32 k = t->k; void** q = t->q; VV_0013d564* v = (VV_0013d564*)fn_003a18e8(fn_00549058(), k); if (v) { X_0013d564 x = fn_005527ec(k); if (fn_0055b318(&x)) { void* m = fn_00034814(v->get(3), 0, S_n, 0); fn_0054d0dc(m, fn_00559934(&x), *q); } *o = 1; } }
// as .fn_0013d564 0013d564
