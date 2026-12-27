/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[20];
    u32 flags;
};

struct Manager {
    char pad_2[2884];
    Record* recs;
    char pad_3[2];
    u16 cur;
};

extern Manager* g_00428a00_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00428a00(Value* args) {
    Record* r = &g_00428a00_0->recs[g_00428a00_0->cur];
    for (int i = 0; i < 6; i++) {
        int v = fn_00041b4c(args++);
        r->flags |= v << (i * 4);
    }
    return 1;
}
}
