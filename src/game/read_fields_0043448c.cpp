/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Is {
    char pad_1[8];
    u8 a, b, c;
    char pad_2[5];
};

struct It {
    int a, b, c, d;
    u8 e, f;
};

struct Sub {
    char pad_3[48];
    Is* q;
    u16 m;
    u16 j;
    u16 count;
    u16 k;
    It* list;
    char pad_4[16];
};

struct Record {
    char pad_5[12];
    u16 count, k;
    Sub* list;
};

struct Manager {
    char pad_6[4];
    void* ok;
    char pad_7[4];
    int cur;
    Record* recs;
};

extern Manager* g_0043448c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0043448c(Value* args) {
    Record* o = &g_0043448c_0->recs[g_0043448c_0->cur];
    if (!o->list) {
        return 0;
    }
    if (!o->count) {
        return 0;
    }
    Sub* r = &o->list[o->k];
    if (!r->q) {
        return 1;
    }
    if (r->j >= r->m) {
        return 1;
    }
    r->q[r->j].a = fn_00041b4c(args++);
    r->q[r->j].b = fn_00041b4c(args++);
    r->q[r->j].c = fn_00041b4c(args++);
    return 1;
}
}
