#include "wkc2.h"
struct WW; typedef int LT; struct W { char z[404]; void* v; }; struct S; struct unk_003628b0_a0_8; struct S { char z0[8]; unk_003628b0_a0_8* a8; };
struct unk_003628b0_a0_8 { char pad_0[268]; u32 f_10c; }; extern char g_003628b0_0[];
extern "C" {
void* fn_003a16b0(u32, u32); void* fn_003faa44(u16); void* fn_00396070(u32, short, short, int); void fn_00396184(u32, int, short, u32, int, int);

extern "C" void fn_003628b0(S* s, int a1) { char* t1; char* t2; u32 v0; LT v1; LT v38; u32 v55; LT v62; char* v63;   v0 = (u32)(s->a8->f_10c); t1 = (char*)(fn_003a16b0((u32)(v0), (u32)(fn_003faa44(u16(a1))))); if (t1 != 0) { if ((s16(a1)) <= 6) {  for (v1 = (int)(0); v1 < 3; v1++) {  for (v38 = (int)(0); v38 < 7; v38++) { t2 = (char*)(fn_00396070((u32)(t1), s16(v1), s16(v38), 0)); if (t2 != 0) { FIELD(u8, t2, 6) = 0; FIELD(u32, t2, 0) = 0; FIELD(u16, t2, 4) = 0; }  }  } switch ((int)((FIELD(u32, (char*)g_003628b0_0 + ((s16(a1)) * 28), 0)))) { case 0:  break; default:  v55 = (u32)(FIELD(u32, (char*)g_003628b0_0 + ((s16(a1)) * 28), 0)); v62 = (int)(0); v63 = (char*)((char*)g_003628b0_0 + ((s16(a1)) * 28)); do { fn_00396184((u32)(t1), 0, s16(v62), (u32)(v55), 0, 3); v55 = (u32)(FIELD(u32, v63, 4)); v62 = (int)(v62 + 1); v63 = (char*)((char*)v63 + 4); } while (v55 != 0);  break; } } }   }
}
