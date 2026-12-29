#include "wkc2.h"
struct M; struct L; struct M; struct LH { L* v; bool ok() const { return v != 0; } }; extern "C" { int fn_00bc6350(LH*, const char*); void fn_00bc62f0(L*); void fn_00bc6120(L*, const char*, int); void fn_00bc6250(L*, int); int fn_00bc6210(L*, int, int); void fn_00bc6360(L*, M*); void fn_00bc6200(L*, float); void fn_00bc6340(LH*, int); void fn_00bc6330(LH*); }
static inline void si(L* v, const char* n, const int& x) { fn_00bc6120(v, n, -1); fn_00bc6250(v, x); fn_00bc6210(v, -3, 0); }
static inline void sp(L* v, const char* n, M* const& x) { fn_00bc6120(v, n, -1); fn_00bc6360(v, x); fn_00bc6210(v, -3, 0); }
static inline void sf(L* v, const char* n, const float& x) { fn_00bc6120(v, n, -1); fn_00bc6200(v, x); fn_00bc6210(v, -3, 0); }
struct N { char p[45445]; u8 b45445; }; struct C;
struct M { float f0, f4; char p1[52]; int k60; N* k64; void* k68; void* k72; char p2[2612]; u8 b2688; char p3[1163]; u8 b3852; char p4[348]; u8 b4201; char p5[2]; LH* k4204; };
struct C { M* m; LH* h; float f8, f12; char p1[12]; u32 k28[3]; u32 k40[3]; u32 k52[3]; u32 z; char p2[4]; int k72; char p3[788]; u8 b864; };
extern "C" void fn_002873a8(M* m, LH* h, int* e) { if (h == 0 || !h->ok()) return; L* v = h->v; if (fn_00bc6350(h, "battle_event") < 0) return; fn_00bc62f0(v); si(v, "chara_id", m->k60); sp(v, "p_data", m); fn_00bc62f0(v); si(v, "type", e[0]); si(v, "chara_id", e[1]); si(v, "pre_state", e[2]); si(v, "now_state", e[3]); fn_00bc6340(h, 1); fn_00bc6330(h); }
