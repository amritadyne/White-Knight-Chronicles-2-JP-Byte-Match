/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Sub {
    char pad_1[12];
    Any a;
    int b;
    int c;
    int d;
    int g;
    int heap_ptr;
    int e;
    int f;
    char pad_2[20];
    int k;
    char pad_3[12];
};

struct Record {
    char pad_4[12];
    u16 count;
    u16 cur;
    Sub* list;
};

struct Manager {
    char pad_5[12];
    int cur;
    Record* recs;
};

extern Manager* g_004346c0_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004346c0(Value* args) {
    if (!g_004346c0_0->recs[g_004346c0_0->cur].list) {
        return 0;
    }
    if (!g_004346c0_0->recs[g_004346c0_0->cur].count) {
        return 0;
    }
    Sub* r = &g_004346c0_0->recs[g_004346c0_0->cur].list[g_004346c0_0->recs[g_004346c0_0->cur].cur];
    r->a.i = 0;
    r->b = 0;
    r->c = 0;
    r->d = 0;
    r->e = 0;
    r->f = 0;
    r->g = 0;
    r->heap_ptr = 0;
    r->k = 0;
    r->a.i = fn_00041b4c(args);
    return 1;
}
}
