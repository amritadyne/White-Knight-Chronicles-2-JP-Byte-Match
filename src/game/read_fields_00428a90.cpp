/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[8];
    u16 v[4];
    char pad_2[8];
};

struct Manager {
    char pad_3[2884];
    Record* recs;
    char pad_4[2];
    u16 cur;
};

extern Manager* g_00428a90_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00428a90(Value* args, int argc) {
    Record* r = &g_00428a90_0->recs[g_00428a90_0->cur];
    for (int i = 0; i < argc; i++) {
        r->v[i] = fn_00041b4c(args++);
    }
    return 1;
}
}
