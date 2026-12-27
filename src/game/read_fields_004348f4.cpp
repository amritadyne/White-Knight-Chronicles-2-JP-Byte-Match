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
    int a;
    int b;
    int d;
    int c;
    char pad_1[12];
};

struct Record {
    char pad_2[4];
    u16 count;
    u16 cur;
    Sub* list;
    char pad_3[8];
};

struct Manager {
    char pad_4[12];
    int cur;
    Record* recs;
};

extern Manager* g_004348f4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004348f4(Value* args) {
    if (!g_004348f4_0->recs[g_004348f4_0->cur].list) {
        return 0;
    }
    if (!g_004348f4_0->recs[g_004348f4_0->cur].count) {
        return 0;
    }
    Record* q = &g_004348f4_0->recs[g_004348f4_0->cur];
    Sub* r = &q->list[q->cur];
    r->a = fn_00041b4c(args++);
    r->b = fn_00041b4c(args++);
    r->c = fn_00041b4c(args++);
    *(int*)&r->d = fn_00041b4c(args);
    q->cur++;
    return 1;
}
}
