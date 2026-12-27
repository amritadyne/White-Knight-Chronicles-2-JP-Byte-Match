/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[4];
    u8 v[3];
    char pad_2[5];
};

struct Manager {
    char pad_3[32];
    int cur;
    Record* recs;
};

extern Manager* g_004aad50_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004aad50(Value* args) {
    Record* q = g_004aad50_0->recs;
    if (!q) {
        return 0;
    }
    Record* r = &q[g_004aad50_0->cur];
    for (int i = 0; i < 3; i++) {
        r->v[i] = fn_00041b4c(args++);
    }
    return 1;
}
}
