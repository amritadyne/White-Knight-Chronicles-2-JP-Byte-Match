/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Sub {
    int x;
    u8 v[11];
};

struct Record {
    int a, b;
    Sub* list;
};

struct Manager {
    int k;
    char pad_1[56];
    int ok;
    Record* recs;
    char pad_2[4];
    int cur;
};

extern Manager* g_00437558_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00437558(Value* args) {
    if (!g_00437558_0->ok) {
        return 0;
    }
    Record* q = &g_00437558_0->recs[g_00437558_0->cur];
    if (!q) {
        return 0;
    }
    Sub* r = &q->list[g_00437558_0->k];
    if (!r) {
        return 0;
    }
    r->v[0] = fn_00041b4c(args++);
    r->x = fn_00041b4c(args++);
    r->v[3] = fn_00041b4c(args++);
    r->v[4] = fn_00041b4c(args++);
    r->v[5] = fn_00041b4c(args++);
    r->v[6] = fn_00041b4c(args++);
    r->v[7] = fn_00041b4c(args++);
    r->v[8] = fn_00041b4c(args++);
    r->v[9] = fn_00041b4c(args++);
    r->v[10] = fn_00041b4c(args++);
    r->v[1] = fn_00041b4c(args++);
    r->v[2] = fn_00041b4c(args++);
    g_00437558_0->k++;
    return 1;
}
}
