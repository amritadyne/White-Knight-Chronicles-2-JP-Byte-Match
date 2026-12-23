/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[4];
    u32 flags;
};

struct Manager {
    int ok;
    char pad_2[16];
    int cur;
    Record* recs;
};

extern Manager* g_00446d34_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_00446d34(Value* args) {
    if (!g_00446d34_0->ok) {
        return 0;
    }
    Record* r = &g_00446d34_0->recs[g_00446d34_0->cur];
    for (int i = 0; i != 19; i++) {
        int v = fn_00041b4c(args++);
        if (v != 0) {
            r->flags |= 1 << v;
        }
    }
    return 1;
}
}
