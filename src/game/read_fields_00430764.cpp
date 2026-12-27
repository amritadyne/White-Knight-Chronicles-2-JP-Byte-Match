/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[8];
    int v[4];
};

struct Manager {
    char pad_2[4];
    int cur;
    char pad_3[64];
    Record* recs;
};

extern Manager* g_00430764_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00430764(Value* args, int argc) {
    Record* r = &g_00430764_0->recs[g_00430764_0->cur];
    for (int i = 0; i < argc; i++) {
        r->v[i] = fn_00041b4c(args++);
    }
    return 1;
}
}
