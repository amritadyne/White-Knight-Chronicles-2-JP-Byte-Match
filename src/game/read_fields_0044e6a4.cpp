/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" u32 fn_004367a4(u32);
struct It {
    u8 v[10];
};

struct R68 {
    char pad_1[28];
    u16* a;
    char pad_2[28];
    u16* b;
    It* c;
};

struct R44 {
    char pad_3[32];
    R68* l;
    char pad_4[8];
};

struct Manager {
    char pad_5[4];
    u16 i;
    u16 j;
    char pad_6[1308];
    int cur;
    R44* recs;
};

extern Manager* g_0044e6a4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0044e6a4(Value* args) {
    u16 x = fn_004367a4(fn_00041b4c(args++));
    u32 y = fn_004367a4(fn_00041b4c(args++));
    int x0 = fn_00041b4c(args++);
    int x1 = fn_00041b4c(args++);
    int x2 = fn_00041b4c(args++);
    int x3 = fn_00041b4c(args++);
    int x4 = fn_00041b4c(args++);
    int x5 = fn_00041b4c(args++);
    int x6 = fn_00041b4c(args++);
    int x7 = fn_00041b4c(args++);
    R68* r = &g_0044e6a4_0->recs[g_0044e6a4_0->cur].l[g_0044e6a4_0->i];
    u16* p = &r->a[g_0044e6a4_0->j];
    u16* q = &r->b[g_0044e6a4_0->j];
    It* t = &r->c[g_0044e6a4_0->j];
    *p = x;
    *q = y;
    t->v[2] = x0;
    t->v[3] = x1;
    t->v[4] = x2;
    t->v[5] = x3;
    t->v[6] = x4;
    t->v[8] = x6;
    t->v[7] = x7;
    t->v[9] = x5;
    g_0044e6a4_0->j++;
    return 1;
}
}
