/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct P {
    int a;
    Any b;
};

struct Record {
    char pad_1[36];
    P* list;
    int x;
};

struct Manager {
    char pad_2[4];
    u16 k;
    char pad_3[1310];
    int cur;
    Record* recs;
};

extern Manager* g_0044c144_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0044c144(Value* args) {
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args);
    Manager* m = g_0044c144_0;
    u16 k = m->k;
    P* p = &m->recs[m->cur].list[k];
    p->b.i = y;
    p->a = x;
    m->k = k + 1;
    return 1;
}
}
