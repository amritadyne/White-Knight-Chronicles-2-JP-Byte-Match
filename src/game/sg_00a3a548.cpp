#include "wkc2.h"
struct Ss_00a3a548 { char z[1040]; void* m_1040; char y[84]; int m_1128; }; extern "C" int fn_00a45df0(u32, u32, void*);
u32 f_00a3a548(Ss_00a3a548* s, u32 a, u32 b) { if (!s->m_1128) return 4; return fn_00a45df0(a, b, s->m_1040) == 0 ? 0 : 20; }
// as ._Z10f_00a3a548P11Ss_00a3a548jj 00a3a548
