/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct P {
    int a, b, c;
};

struct Record {
    char pad_1[4];
    int x;
    P v[9];
};

struct Manager {
    char pad_2[64];
    int cur;
    Record* recs;
};

extern Manager* g_00448a0c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00448a0c(Value* args) {
    if (!g_00448a0c_0->recs) {
        return 0;
    }
    Record* r = &g_00448a0c_0->recs[g_00448a0c_0->cur];
    Value* v = args;
    P* p = r->v;
    for (int i = 0; i < 2; i++) {
        p->c = fn_00041b4c(v++);
        p++;
    }
    r->x = fn_00041b4c(&args[2]);
    return 1;
}
}
