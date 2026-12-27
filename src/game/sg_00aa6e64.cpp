#include "wkc2.h"
struct Rg_00aa6e64 { u16 a0, b0, c0, a6, b6, c6; s16 v[32]; };
#define GM(t,k) ((((u16*)t)[k/2+1] << 16) | (((u64)((u16*)t)[k/2+2] << 32) | (((u16*)t)[k/2])))
#define OM(t,k,m) { u16* p = (u16*)t; s64 z = ((((p[k/2+1] << 16) | ((u64)p[k/2+2] << 32)) | (p[k/2])) | (m)); p[k/2] = z; p[k/2+1] = z >> 16; p[k/2+2] = z >> 32; }
extern "C" { void fn_00a92520(); void fn_00a91634(); }
void f_00aa6e64(Rg_00aa6e64* t, int n, int x) { if ((u32)(n - 6) <= 31) { if (((s64)GM(t, 6) >> n) & 1 && ((s16*)t)[n] == x) return; fn_00a92520(); ((s16*)t)[n] = x; OM(t, 6, (u64)1 << n); OM(t, 0, (u64)1 << n); fn_00a91634(); } }
// as ._Z10f_00aa6e64P11Rg_00aa6e64ii 00aa6e64
