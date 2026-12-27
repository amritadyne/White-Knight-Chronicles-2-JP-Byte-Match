/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    u16 z;
    u16 y : 12, bits : 4;
    u16 q[4];
};

struct Manager {
    char pad_1[2892];
    Record* recs;
    char pad_2[2];
    u16 cur;
};

extern Manager* g_0042871c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0042871c(Value* args, int argc) {
    Record* r = &g_0042871c_0->recs[g_0042871c_0->cur];
    int i = 0;
    while (i < argc) {
        if (fn_00041b4c(args++)) {
            r->bits |= 1 << i;
        }
        i++;
    }
    return 1;
}
}
