#include "wkc2.h"
struct U { char z[404]; void* q; }; extern "C" { u64 fn_00048e64(U*, int, int); void fn_0004dfc8(U*, void*, u32, int, bool);
extern "C" void fn_0076f7dc(void* s, U* u, s16 k, int on) { void* q = u->q; s16 j = on == 1 ? 5 + k : k; for (int i = 0; i < 10; i++) { bool b = i == j; u32 h = i; h = fn_00048e64(u, 1535, 210) + h; fn_0004dfc8(u, q, h, 1, b); } } }
