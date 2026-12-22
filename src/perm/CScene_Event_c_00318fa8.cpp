#include "wkc2.h"
extern "C" {

struct rec88_3206b0 { char d[216]; };

struct sub_3206b0 { char p0[4]; u16 n; char p6[6]; u32* pbase; u32 off; };

void* fn_00318fa8(char* a0, u32 a1) {
    sub_3206b0* s = (sub_3206b0*)(a0 + 16);
    rec88_3206b0* base = (rec88_3206b0*)*s->pbase;
    u16* tbl = (u16*)((char*)base + s->off);
    if (tbl == 0) return 0;
    if (a1 >= s->n) return 0;
    u32 idx = tbl[a1];
    if (idx == 0) return 0;
    rec88_3206b0* r = &base[idx - 1];
    if (r != 0) return r;
    return 0;
}

}
